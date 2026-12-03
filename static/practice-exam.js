// Academic practice. Drafts stay in this tab, separately for each learner and set.
const examSkills = ["listening", "reading", "writing", "speaking"];
const examMinutes = [30, 60, 60, 14];
let examSession;
let examClock;
let examRequest = 0;

function examKey(number) {
  return `practice-v1-${state.auth.user?.id ?? "guest"}-${number}`;
}

function saveExam() {
  const {key, draft} = examSession;
  sessionStorage.setItem(key, JSON.stringify(draft));
}

function openPracticeExam() {
  switchView("exam");
  clearInterval(examClock);
  examRequest++;
  document.getElementById("view-exam").innerHTML = `
    <div class="card">
      <h2>Luyện thi IELTS Academic · 4 kỹ năng</h2>
      <p>Mỗi bộ có 40 câu nghe, 40 câu đọc, 2 bài viết và 3 phần nói. Bộ 1 có 4 phần nghe và 3 bài đọc dài. Bộ 2–5 ghép các bài ngắn để luyện sức bền. Một số bài được dùng lại giữa các bộ.</p>
      <p>Đồng hồ gợi ý thời gian từng kỹ năng, vẫn chạy khi rời trang. Có thể làm tiếp khi hết giờ. Bản nháp lưu trong thẻ trình duyệt này. Phần nghe dùng giọng máy và cho phép nghe lại.</p>
      <p>Hệ thống chấm Nghe và Đọc theo số câu đúng, gợi ý dạng cần ôn. Bạn có thể chuyển bài Viết và bản chép lời Nói sang công cụ AI sau khi xem kết quả.</p>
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
      {section: 0, answers: {}, started: {}, finished: false};
    examSession = {key, number, paper, draft};
    if (draft.finished) await showExamResults();
    else renderExamSection();
  } catch (error) { showToast(error.message); }
}

function examQuestion(q, key, number) {
  const value = examSession.draft.answers[key] || "";
  const multiple = q.qtype === "Multiple Answer";
  const choices = (q.options || []).map(option => `<label class="option-label">
    <input type="${multiple ? "checkbox" : "radio"}" name="${key}" value="${esc(option)}"
      ${value.split(" | ").includes(option) ? "checked" : ""}>${esc(option)}</label>`).join("");
  return `<fieldset class="question-card"><legend>${number}. ${esc(q.question)}</legend>
    ${choices || `<input name="${key}" aria-label="Câu ${number}" value="${esc(value)}">`}</fieldset>`;
}

function captureExamAnswer(event) {
  const input = event.target;
  if (!input.name || examSession.key !== examKey(examSession.number)) return;
  const value = input.type === "checkbox"
    ? Array.from(input.closest("fieldset").querySelectorAll(":checked"), box => box.value).join(" | ")
    : input.value;
  examSession.draft.answers[input.name] = value;
  if (input.tagName === "TEXTAREA") input.nextElementSibling.textContent = wordCount(value) + " từ";
  saveExam();
}

function wordCount(value) {
  return value.trim().split(/\s+/).filter(Boolean).length;
}

function examTextTask(skill, item, index) {
  const key = skill + "-" + index;
  const value = examSession.draft.answers[key] || "";
  const writing = skill === "writing";
  const prompt = writing
    ? `<p>${item.time_minutes} phút · Tối thiểu ${item.min_words} từ</p>
       <div class="exam-source">${esc(item.prompt)}</div>${renderMarkdownTablePreview(item.prompt)}`
    : `<p>${esc(item.examiner_intro)}</p>
       ${index === 1 ? "<p>Chuẩn bị 1 phút, nói 1–2 phút.</p>" : ""}
       ${[...item.questions, ...(item.cue_card_bullets || [])].map(line => `<p>• ${esc(line)}</p>`).join("")}`;
  return `<article class="card"><h3>${esc(item.title || item.part + " · " + item.topic)}</h3>
    ${prompt}<label>${writing ? "Bài viết" : "Bản chép lời sau khi tự nói"}
    <textarea rows="8" name="${key}">${esc(value)}</textarea><small>${wordCount(value)} từ</small></label></article>`;
}

function renderExamSection() {
  stopBrowserSpeech();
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
        ? `<button class="btn btn-mint" onclick="speakDialogueWithBrowser(examSession.paper.listening[${part}].dialogue)">Nghe ${esc(item.part)}</button>
           <button class="btn btn-ghost" onclick="stopBrowserSpeech()">Dừng</button>`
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
  const answered = result.details.filter(d => draft.answers[d.key]).length;
  const focus = result.errors.slice(0,3).map(([kind,n]) => `${esc(kind)} (${n})`).join(", ");
  return `<article class="card"><h3>${skill.toUpperCase()} · ${result.correct}/40 đúng · ${40-answered} bỏ trống</h3>
    <p>${focus ? "Dạng cần ôn, tính cả câu bỏ trống — "+focus : "Đúng toàn bộ câu hỏi."}</p>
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

async function showExamResults(finish = false) {
  const current = examSession;
  const {number,draft,paper} = current;
  try {
    const scores = await api(`/api/practice-exams/${number}/grade`, {
      method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(Object.fromEntries(Object.entries(draft.answers).filter(([key]) => /^(reading|listening)-/.test(key))))
    });
    if (current !== examSession || state.view !== "exam" || current.key !== examKey(number)) return;
    stopBrowserSpeech();
    clearInterval(examClock);
    draft.finished = finish || draft.finished;
    saveExam();
    document.getElementById("view-exam").innerHTML = `<div class="card">
      <h2>Bộ ${number} · Kết quả luyện tập</h2>
      <p>Điểm thô dùng để chọn dạng cần ôn. Bài viết và bài nói cần nhận xét riêng. Hãy đối chiếu mức độ trả lời đúng đề, cách nối ý, từ vựng, ngữ pháp và nghe lại phát âm khi luyện nói.</p>
      <div class="btn-group"><button class="btn btn-mint" onclick="examSession.draft.finished=false;renderExamSection()">Tiếp tục làm bài</button>
      <button class="btn btn-ghost" onclick="openPracticeExam()">Chọn bộ khác</button>
      <button class="btn btn-ghost" onclick="restartExam()">Làm lại từ đầu</button></div></div>
      ${["writing","speaking"].map(skill=>`<article class="card"><h3>${skill.toUpperCase()}</h3>
        ${paper[skill].map((item,i)=>`<details><summary>${esc(item.title || item.topic)}</summary>
          <p class="exam-source">${esc(draft.answers[skill+"-"+i] || "Chưa nhập bài")}</p>
          <p>${esc((item.outline_tips_vi || item.tips_vi || []).join(" "))}</p>
          ${writingExample(item.title)}
          <button class="btn btn-ghost" onclick="transferExamAnswer('${skill}',${i})">Mở trong công cụ AI</button></details>`).join("")}</article>`).join("")}
      ${reviewObjective("listening",scores.listening)}${reviewObjective("reading",scores.reading)}`;
    window.scrollTo(0,0);
  } catch(error) { showToast(error.message); }
}

function restartExam() {
  if (!confirm("Xóa bản nháp của bộ này trong thẻ hiện tại và đặt lại đồng hồ?")) return;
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
    updateWritingWordCount(item.min_words);
  } else {
    state.speakingData = item;
    openAiTool("speaking");
    document.getElementById("sp-answer-box").value = answer;
  }
}
