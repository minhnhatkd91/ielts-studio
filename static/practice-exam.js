// Academic practice. Drafts stay in this tab, separately for each learner and set.
const examSkills = ["listening", "reading", "writing", "speaking"];
const examMinutes = [30, 60, 60, 14];
let examSession;
let examClock;
let examRequest = 0;
let examVoiceRecorder = null;
let examVoiceStream = null;
let examVoiceActiveKey = "";
const examVoiceClips = {};
const examVoiceBlobs = {};
let clipOwner = "";

function examKey(number) {
  return `practice-v1-${state.auth.user?.id ?? "guest"}-${number}`;
}

function saveExam() {
  const {key, draft} = examSession;
  sessionStorage.setItem(key, JSON.stringify(draft));
}

function stopExamVoiceRecorder() {
  if (examVoiceRecorder && examVoiceRecorder.state === "recording") {
    try { examVoiceRecorder.stop(); } catch (_) {}
  }
  if (examVoiceStream) {
    try { examVoiceStream.getTracks().forEach(t => t.stop()); } catch (_) {}
    examVoiceStream = null;
  }
}

function clearExamVoiceClips() {
  Object.values(examVoiceClips).forEach(url => {
    try { URL.revokeObjectURL(url); } catch (_) {}
  });
  Object.keys(examVoiceClips).forEach(k => delete examVoiceClips[k]);
  Object.keys(examVoiceBlobs).forEach(k => delete examVoiceBlobs[k]);
}

function speakExamDialogue(part, rate = 0.94) {
  const turns = examSession?.paper?.listening?.[part]?.dialogue || [];
  if (!turns.length) return;
  speakWithBrowser(turns.map(t => t.text).join(" "), rate);
}

function openPracticeExam() {
  switchView("exam");
  clearInterval(examClock);
  stopExamVoiceRecorder();
  examSkills.forEach((_, idx) => stopAudioPoll(`exam_${idx}`));
  examRequest++;
  document.getElementById("view-exam").innerHTML = `
    <div class="card">
      <h2>Luyện thi IELTS Academic · 4 kỹ năng</h2>
      <p>Mỗi bộ có 40 câu nghe, 40 câu đọc, 2 bài viết và 3 phần nói. Bộ 1 có 4 phần nghe và 3 bài đọc dài. Bộ 2–5 ghép các bài ngắn để luyện sức bền (một số nguồn có lặp lại giữa các bộ).</p>
      <p>Đồng hồ gợi ý thời gian từng kỹ năng, vẫn chạy khi rời trang và vẫn cho làm tiếp khi hết giờ. Phần nghe ưu tiên giọng bản xứ từ máy chủ kèm tốc độ phát (dự phòng giọng máy trình duyệt); phần nói có nút ghi âm để bạn tự nghe lại phát âm.</p>
      <p>Hệ thống chấm Nghe và Đọc theo số câu đúng, phân tích dạng hay sai và cho phép lưu điểm vào hồ sơ (+25 XP). Bạn cũng có thể chuyển bài Viết và bài Nói sang Công cụ AI sau khi xem kết quả.</p>
      <div class="btn-group">${[1,2,3,4,5].map(n => `<button class="btn btn-mint" onclick="loadPracticeExam(${n})">Bộ ${n} · ${sessionStorage.getItem(examKey(n)) ? "Tiếp tục" : "Bắt đầu"}</button>`).join("")}</div>
    </div>`;
}

async function loadPracticeExam(number) {
  const request = ++examRequest;
  const key = examKey(number);
  try {
    const paper = await api(`/api/practice-exams/${number}`);
    if (request !== examRequest || state.view !== "exam" || key !== examKey(number)) return;
    const draft = JSON.parse(sessionStorage.getItem(key) || "null") ||
      {section: 0, answers: {}, started: {}, finished: false, savedToDb: false};
    draft.attemptId ??= crypto.randomUUID();
    if (clipOwner !== draft.attemptId) clearExamVoiceClips();
    clipOwner = draft.attemptId;
    examSession = {key, number, paper, draft};
    saveExam();
    if (draft.finished) await showExamResults();
    else renderExamSection();
  } catch (error) { showToast(error.message); }
}

function examQuestion(q, key, number) {
  const value = examSession.draft.answers[key] || "";
  const multiple = q.qtype === "Multiple Answer";
  const choices = (q.options || []).map(option => `<label class="option-label">
    <input type="${multiple ? "checkbox" : "radio"}" name="${key}" value="${esc(option)}"
      ${value.split(" | ").includes(option) ? "checked" : ""}><span>${esc(option)}</span></label>`).join("");
  return `<fieldset class="question-card"><legend>${number}. ${esc(q.question)}</legend>
    ${choices || `<input type="text" name="${key}" aria-label="Câu ${number}" value="${esc(value)}" placeholder="Nhập đáp án ngắn...">`}</fieldset>`;
}

function captureExamAnswer(event) {
  const input = event.target;
  if (!input.name || !examSession || examSession.key !== examKey(examSession.number)) return;
  const value = input.type === "checkbox"
    ? Array.from(input.closest("fieldset").querySelectorAll(":checked"), box => box.value).join(" | ")
    : input.value;
  examSession.draft.answers[input.name] = value;

  if (input.tagName === "TEXTAREA") {
    const counter = input.closest("label")?.querySelector("small");
    if (counter) counter.textContent = wordCount(value) + " từ";
  }
  saveExam();
}

function wordCount(value) {
  return value.trim().split(/\s+/).filter(Boolean).length;
}

async function toggleExamMic(partIndex) {
  const key = `speaking-${partIndex}`;
  const btn = document.getElementById(`ex-rec-btn-${partIndex}`);
  const dot = document.getElementById(`ex-rec-dot-${partIndex}`);
  const slot = document.getElementById(`ex-rec-slot-${partIndex}`);

  if (examVoiceRecorder?.state === "recording" && examVoiceActiveKey === key) {
    examVoiceRecorder.stop();
    if (btn) btn.textContent = "🎙️ Ghi âm lại";
    if (dot) dot.classList.remove("live");
    return;
  }
  stopExamVoiceRecorder();
  if (!navigator.mediaDevices?.getUserMedia || typeof MediaRecorder === "undefined") {
    showToast("Trình duyệt chưa hỗ trợ ghi âm trực tiếp.");
    return;
  }
  try {
    const owner = examSession;
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    if (owner !== examSession || state.view !== "exam" || owner.draft.section !== 3) { stream.getTracks().forEach(t => t.stop()); return; }
    examVoiceStream = stream;
    examVoiceActiveKey = key;
    const chunks = [];
    const mr = new MediaRecorder(stream);
    examVoiceRecorder = mr;
    mr.ondataavailable = (e) => { if (e.data.size > 0) chunks.push(e.data); };
    mr.onstop = async () => {
      try { stream.getTracks().forEach(t => t.stop()); } catch (_) {}
      if (examVoiceStream === stream) examVoiceStream = null;
      if (owner !== examSession || clipOwner !== owner.draft.attemptId) return;
      const mime = mr.mimeType || "audio/webm";
      const blob = new Blob(chunks, { type: mime });
      if (examVoiceClips[key]) { try { URL.revokeObjectURL(examVoiceClips[key]); } catch (_) {} }
      examVoiceBlobs[key] = blob;
      examVoiceClips[key] = URL.createObjectURL(blob);
      const curSlot = document.getElementById(`ex-rec-slot-${partIndex}`);
      if (curSlot) {
        curSlot.innerHTML = `<div class="self-audio-box"><strong>🎧 Giọng ghi âm của bạn:</strong><audio controls src="${esc(examVoiceClips[key])}"></audio></div>`;
      }
      if (state.auth.authenticated) {
        let filename = "speaking.webm";
        if (mime.includes("mp4") || mime.includes("m4a") || mime.includes("aac")) filename = "speaking.m4a";
        else if (mime.includes("ogg")) filename = "speaking.ogg";
        const fd = new FormData();
        fd.append("audio", blob, filename);
        try {
          const res = await api("/api/transcribe", { method: "POST", body: fd });
          if (res.transcript && examSession === owner && examVoiceBlobs[key] === blob) {
            const prior = owner.draft.answers[key] || "";
            const value = [prior.trim(), res.transcript].filter(Boolean).join("\n");
            owner.draft.answers[key] = value;
            saveExam();
            const box = document.querySelector(`textarea[name="${key}"]`);
            if (box) {
              box.value = value;
              const counter = box.closest("label")?.querySelector("small");
              if (counter) counter.textContent = wordCount(value) + " từ";
            }
            showToast("Đã ghi âm & chuyển lời nói thành văn bản!");
          }
        } catch (_) {
          showToast("Đã lưu bản ghi âm để bạn tự nghe lại.");
        }
      } else {
        showToast("Đã lưu bản ghi âm để bạn tự nghe lại.");
      }
    };
    mr.start();
    if (btn) btn.textContent = "⏹ Dừng ghi âm";
    if (dot) dot.classList.add("live");
    showToast("Đang ghi âm Speaking... Bấm Dừng khi nói xong.");
  } catch (err) {
    showToast("Không mở được micro: " + err.message);
  }
}

function examTextTask(skill, item, index) {
  const key = skill + "-" + index;
  const value = examSession.draft.answers[key] || "";
  const writing = skill === "writing";
  const prompt = writing
    ? `<p>${item.time_minutes} phút · Tối thiểu ${item.min_words} từ</p>
       <div class="exam-source">${esc(item.prompt)}</div>${renderMarkdownTablePreview(item.prompt)}`
    : `<p>${esc(item.examiner_intro)}</p>
       ${index === 1 ? "<p class=\"muted\">Chuẩn bị 1 phút, nói liên tục 1–2 phút.</p>" : ""}
       ${[...item.questions, ...(item.cue_card_bullets || [])].map(line => `<p>• ${esc(line)}</p>`).join("")}
       <div class="recorder-box mt-sm">
         <span class="rec-dot" id="ex-rec-dot-${index}"></span>
         <button type="button" class="btn btn-coral btn-sm" id="ex-rec-btn-${index}" onclick="toggleExamMic(${index})">🎙️ Ghi âm tự luyện nói</button>
         <span class="muted">Thu âm trực tiếp để nghe lại phát âm hoặc chuyển chữ vào ô ghi chú.</span>
       </div>
       <div id="ex-rec-slot-${index}">${examVoiceClips[key] ? `<div class="self-audio-box"><strong>🎧 Giọng ghi âm của bạn:</strong><audio controls src="${esc(examVoiceClips[key])}"></audio></div>` : ""}</div>`;
  return `<article class="card"><h3>${esc(item.title || item.part + " · " + item.topic)}</h3>
    ${prompt}<label class="mt-sm">${writing ? "Bài viết" : "Bản chép lời / ghi chú sau khi tự nói"}
    <textarea rows="8" name="${key}">${esc(value)}</textarea><small>${wordCount(value)} từ</small></label></article>`;
}

function examListeningBar(item, part) {
  if (item.audio_url) {
    return `<div class="audio-bar" id="ex-aud-${part}">
      <audio id="ex-audio-${part}" controls src="${esc(item.audio_url)}"></audio>
      <button type="button" class="btn btn-sm btn-ghost" onclick="setAudioSpeed('ex-audio-${part}', 0.85)">0.85x</button>
      <button type="button" class="btn btn-sm btn-ghost" onclick="setAudioSpeed('ex-audio-${part}', 1.0)">1.0x</button>
      <button type="button" class="btn btn-sm btn-ghost" onclick="setAudioSpeed('ex-audio-${part}', 1.15)">1.15x</button>
      <button type="button" class="btn btn-sm btn-ghost" onclick="speakExamDialogue(${part}, 0.94)">Giọng máy</button>
    </div>`;
  }
  return `<div class="audio-bar" id="ex-aud-${part}">
    ${item.audio_pending ? `<span class="status-pill mint"><span class="mini-spinner"></span> Đang thu giọng bản xứ...</span>` : ""}
    <button type="button" class="btn btn-mint btn-sm" onclick="speakExamDialogue(${part}, 0.94)">🔊 Nghe ${esc(item.part)} (1.0x)</button>
    <button type="button" class="btn btn-ghost btn-sm" onclick="speakExamDialogue(${part}, 0.82)">🐢 Chậm (0.85x)</button>
    <button type="button" class="btn btn-ghost btn-sm" onclick="stopBrowserSpeech()">⏹ Dừng</button>
  </div>`;
}

function renderExamSection() {
  stopBrowserSpeech();
  stopExamVoiceRecorder();
  examSkills.forEach((_, idx) => stopAudioPoll(`exam_${idx}`));
  clearInterval(examClock);
  const {draft, paper, number} = examSession;
  const index = draft.section;
  const skill = examSkills[index];
  draft.started[skill] ??= Date.now();
  saveExam();
  let questionNumber = 0;
  const root = document.getElementById("view-exam");
  root.oninput = captureExamAnswer;
  root.innerHTML = `<div class="card-head">
    <button class="btn btn-ghost" onclick="openPracticeExam()">← Chọn bộ</button>
    <strong>Bộ ${number} · ${index+1}/4 · ${skill.toUpperCase()}</strong>
    <button class="btn btn-ghost" onclick="reviewExam()">Xem kết quả tạm thời</button></div>
    <div class="exam-clock" id="exam-clock"></div>
    ${paper[skill].map((item, part) => {
      if (index >= 2) return examTextTask(skill, item, part);
      const source = index === 0
        ? examListeningBar(item, part)
        : `<div class="passage-box">${esc(item.passage)}</div>`;
      return `<article class="card"><h3>${esc(item.title)}</h3>
        <div class="grid-2"><div>${source}${exerciseDiagram(item)}</div><div>
        ${item.questions.map((q,i) => examQuestion(q, skill+"-"+part+"-"+i, ++questionNumber)).join("")}
        </div></div></article>`;
    }).join("")}
    <div class="btn-group">
      ${index ? '<button class="btn btn-ghost" onclick="moveExam(-1)">← Phần trước</button>' : ""}
      <button class="btn btn-mint" onclick="${index === 3 ? "showExamResults(true)" : "moveExam(1)"}">${index === 3 ? "Kết thúc và xem kết quả" : "Phần tiếp theo →"}</button>
    </div>`;

  if (index === 0) {
    paper.listening.forEach((item, part) => {
      if (item.audio_pending && item.bank_id && !item.audio_url) {
        startAudioPoll(`exam_${part}`, item.bank_id, (st) => {
          if (state.view !== "exam" || examSession?.draft?.section !== 0) return;
          if (st.audio_url) {
            item.audio_url = st.audio_url;
            item.audio_pending = false;
            const bar = document.getElementById(`ex-aud-${part}`);
            if (bar) bar.outerHTML = examListeningBar(item, part);
          }
        });
      }
    });
  }

  const clock = document.getElementById("exam-clock");
  function tick() {
    if (!clock.isConnected || state.view !== "exam") return clearInterval(examClock);
    const seconds = Math.ceil((draft.started[skill] + examMinutes[index]*60000 - Date.now())/1000);
    clock.textContent = seconds <= 0 ? "Đã hết thời gian gợi ý · Bạn có thể hoàn thành phần còn lại"
      : `Còn ${Math.floor(seconds/60)}:${String(seconds%60).padStart(2,"0")} / ${examMinutes[index]} phút`;
  }
  tick();
  examClock = setInterval(tick, 1000);
  window.scrollTo(0,0);
}

function moveExam(delta) {
  examSession.draft.section += delta;
  renderExamSection();
}

function reviewExam() {
  showExamResults(false);
}

function reviewObjective(skill, result) {
  const {draft,paper} = examSession;
  const answered = result.details.filter(d => (draft.answers[d.key] || "").trim()).length;
  const wrong = result.details.filter(d => !d.ok && (draft.answers[d.key] || "").trim()).length;
  const skipped = 40 - answered;
  const focus = result.errors.map(([kind,n]) => `${esc(kind)} (${n})`).join(", ");
  return `<article class="card"><h3>${skill.toUpperCase()} · ${result.correct}/40 đúng · ${wrong} sai · ${skipped} bỏ trống</h3>
    <p>${focus ? "Dạng cần ôn (tính cả câu sai và bỏ trống) — "+focus : "Đúng toàn bộ 40 câu hỏi."}</p>
    ${result.details.map((d,i) => {
      const [,part,index] = d.key.split("-");
      const item = paper[skill][part];
      return `<details class="question-card ${d.ok ? "ok" : "wrong"}">
        <summary>${i+1}. ${d.ok ? "Đúng" : "Cần xem lại"} · ${esc(item.questions[index].question)}</summary>
        <p>Bạn trả lời — ${esc(draft.answers[d.key] || "Bỏ trống")}</p>
        <strong>Đáp án — ${esc(d.expected)}</strong>
        <p>${esc(d.evidence)} ${esc(d.note)}</p>
        <details><summary>${esc(item.title)}</summary><div class="exam-source">${esc(item.passage || item.dialogue.map(t=>t.text).join("\n"))}</div>${exerciseDiagram(item)}</details>
      </details>`;
    }).join("")}</article>`;
}

async function saveExamToHistory() {
  if (!examSession) return;
  const {number, draft} = examSession;
  if (draft.savedToDb) {
    showToast("Kết quả bộ này đã được lưu vào hồ sơ.");
    return;
  }
  if (examSession.saving) return;
  const session = examSession;
  session.saving = true;
  const objAnswers = Object.fromEntries(Object.entries(draft.answers).filter(([key]) => /^(reading|listening)-/.test(key)));
  try {
    const res = await api(`/api/practice-exams/${number}/save`, {
      method: "POST",
      headers: {"Content-Type": "application/json", "X-Exam-Attempt": draft.attemptId},
      body: JSON.stringify(objAnswers),
    });
    if (session !== examSession) return;
    draft.savedToDb = true;
    saveExam();
    const btn = document.getElementById("btn-save-exam-db");
    if (btn) {
      btn.textContent = "✓ Đã lưu vào hồ sơ (+25 XP)";
      btn.disabled = true;
    }
    showToast(res.already_saved ? "Lượt thi này đã có trong hồ sơ." : "Đã lưu kết quả và cộng 25 XP.");
    loadHome();
  } catch (err) {
    showToast(err.message);
  } finally {
    session.saving = false;
  }
}

async function showExamResults(finish = false) {
  const current = examSession;
  const {number,draft,paper} = current;
  stopExamVoiceRecorder();
  examSkills.forEach((_, idx) => stopAudioPoll(`exam_${idx}`));
  try {
    const scores = await api(`/api/practice-exams/${number}/grade`, {
      method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(Object.fromEntries(Object.entries(draft.answers).filter(([key]) => /^(reading|listening)-/.test(key))))
    });
    if (current !== examSession || state.view !== "exam" || current.key !== examKey(number)) return;
    stopBrowserSpeech();
    clearInterval(examClock);
    draft.finished = finish || draft.finished;
    saveExam();
    const canSave = state.auth.authenticated;
    document.getElementById("view-exam").innerHTML = `<div class="card">
      <h2>Bộ ${number} · Kết quả luyện tập</h2>
      <p>Điểm thô dùng để chọn dạng cần ôn. Bài viết và bài nói cần nhận xét riêng. Hãy đối chiếu mức độ trả lời đúng đề, cách nối ý, từ vựng, ngữ pháp và nghe lại phát âm khi luyện nói.</p>
      <div class="btn-group">
        <button class="btn btn-mint" onclick="examSession.draft.finished=false;renderExamSection()">Tiếp tục làm bài</button>
        ${canSave ? `<button class="btn btn-teal" id="btn-save-exam-db" onclick="saveExamToHistory()" ${draft.savedToDb ? "disabled" : ""}>${draft.savedToDb ? "✓ Đã lưu vào hồ sơ (+25 XP)" : "💾 Lưu kết quả vào hồ sơ (+25 XP)"}</button>` : ""}
        <button class="btn btn-ghost" onclick="openPracticeExam()">Chọn bộ khác</button>
        <button class="btn btn-ghost" onclick="restartExam()">Làm lại từ đầu</button>
      </div></div>
      ${["writing","speaking"].map(skill=>`<article class="card"><h3>${skill.toUpperCase()}</h3>
        ${paper[skill].map((item,i)=>`<details><summary>${esc(item.title || item.topic)}</summary>
          <p class="exam-source">${esc(draft.answers[skill+"-"+i] || "Chưa nhập bài")}</p>
          ${skill === "speaking" && examVoiceClips[skill+"-"+i] ? `<div class="self-audio-box"><strong>🎧 Giọng ghi âm của bạn:</strong><audio controls src="${esc(examVoiceClips[skill+"-"+i])}"></audio></div>` : ""}
          <p>${esc((item.outline_tips_vi || item.tips_vi || []).join(" "))}</p>
          ${writingExample(item.title)}
          <button class="btn btn-ghost" onclick="transferExamAnswer('${skill}',${i})">Mở trong công cụ AI</button></details>`).join("")}</article>`).join("")}
      ${reviewObjective("listening",scores.listening)}${reviewObjective("reading",scores.reading)}`;
    window.scrollTo(0,0);
  } catch(error) { showToast(error.message); }
}

function restartExam() {
  if (!confirm("Xóa bản nháp của bộ này trong thẻ hiện tại và đặt lại đồng hồ?")) return;
  stopExamVoiceRecorder();
  clearExamVoiceClips();
  sessionStorage.removeItem(examSession.key);
  loadPracticeExam(examSession.number);
}

function transferExamAnswer(skill,index) {
  const item = examSession.paper[skill][index];
  const answer = examSession.draft.answers[skill+"-"+index] || "";
  if (skill === "writing") {
    state.writingData = {taskType:item.task_type, title:item.title, prompt:item.prompt,
                         tips:item.outline_tips_vi, vocab:item.useful_vocab};
    openAiTool(index ? "writing2" : "writing1");
    document.getElementById("wt-essay").value = answer;
    state.writingData.essay = answer;
    updateWritingWordCount(item.min_words);
  } else {
    const blob = examVoiceBlobs["speaking-" + index];
    if (state.lastUserAudioUrl) URL.revokeObjectURL(state.lastUserAudioUrl);
    state.lastUserAudioBlob = blob || null;
    state.lastUserAudioUrl = blob ? URL.createObjectURL(blob) : null;
    state.lastUserAudioFilename = blob?.type.includes("mp4") ? "speaking.m4a" :
      blob?.type.includes("ogg") ? "speaking.ogg" : "speaking.webm";
    state.speakingData = item;
    openAiTool("speaking");
    document.getElementById("sp-answer-box").value = answer;
  }
}
