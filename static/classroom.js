const classSkills = {listening:"Nghe", reading:"Đọc", writing:"Viết", speaking:"Nói"};
const classBandGuide = [
  ["Lớp 1", "Band 0 → 2.0", "Mất gốc / chưa từng học IELTS, cần dựng câu và từ vựng sinh hoạt."],
  ["Lớp 2", "Band 2.0 → 3.0", "Nghe đọc được câu đơn ngắn, cần tập kể chuyện và giao tiếp cơ bản."],
  ["Lớp 3", "Band 3.0 → 4.0", "Có nền tảng ngữ pháp cơ bản, bắt đầu làm quen kỹ năng làm bài IELTS."],
  ["Lớp 4", "Band 4.0 → 5.5", "Hướng tới mục tiêu thi thật IELTS 5.0–5.5 với đủ Task 1, Task 2 và Speaking."]
];
let classData, classUser, classPage = null, classRequest = 0;
let classRecording, classClip, classClipUrl;
const classroom = () => document.getElementById("classroom");

function classDraftKey(level) {
  return `class-practice-v1-${state.auth.user?.id ?? "guest"}-${level}`;
}

function endClassQuestion() {
  classPage = null;
  if (classRecording?.state === "recording") classRecording.stop();
  if (classClipUrl) URL.revokeObjectURL(classClipUrl);
  classClipUrl = classClip = null;
  if (window.speechSynthesis) speechSynthesis.cancel();
}

async function loadClasses() {
  const req = ++classRequest;
  const owner = state.auth.user?.id ?? "guest";
  if (owner !== classUser) { endClassQuestion(); classUser = owner; classData = null; }
  try {
    const data = await api("/api/classes");
    if (req !== classRequest) return;
    classData = data;
    if (!classPage) drawClasses();
  } catch (e) {
    if (!classPage) {
      classroom().innerHTML = `<p>${esc(e.message)}</p><button class="btn btn-ghost" onclick="loadClasses()">Tải lại lớp học</button>`;
    }
  }
}

function showClasses() {
  if (state.view !== "home") switchView("home");
  classroom().scrollIntoView({block:"start", behavior:"smooth"});
  if (!classData) loadClasses();
}

async function courseLesson(id, level) {
  if (id === "practice") {
    try {
      const [title, source, listen, read, write, example, speak, key] = await api("/api/classes/" + level + "/practice");
      const cls = classData?.classes?.[level - 1];
      endClassQuestion();
      classPage = {ex:{source}, level};
      const draftKey = classDraftKey(level);
      const savedDraft = sessionStorage.getItem(draftKey) || "";
      classroom().innerHTML = `
        <div class="card-head">
          <div>
            <button class="btn btn-sm btn-ghost" onclick="endClassQuestion();drawClasses()">← Về lớp học</button>
            <h2 class="mt-xs">${esc(title)}</h2>
          </div>
          ${cls ? `<span class="class-band-pill">Lớp ${level} · ${esc(cls.band)}</span>` : ""}
        </div>
        <div class="question-card">
          <div class="q-title">🎧 Nghe tự luyện</div>
          <p>${esc(listen)}</p>
          <div class="btn-group">
            <button class="btn btn-mint btn-sm" onclick="playClassListening(0.92)">🔊 Nghe chuẩn (1.0x)</button>
            <button class="btn btn-ghost btn-sm" onclick="playClassListening(0.78)">🐢 Nghe chậm (0.8x)</button>
            <button class="btn btn-ghost btn-sm" onclick="stopBrowserSpeech()">⏹ Dừng</button>
          </div>
        </div>
        <div class="question-card">
          <div class="q-title">📖 Đọc hiểu</div>
          <blockquote>${esc(read)}</blockquote>
        </div>
        <div class="question-card">
          <div class="q-title">✍️ Viết nháp</div>
          <p>${esc(write)}</p>
          <textarea id="class-practice-draft" aria-label="Viết nháp để tự luyện" rows="4" placeholder="Nhập câu trả lời tiếng Anh của bạn tại đây (tự lưu nháp trong phiên học)...">${esc(savedDraft)}</textarea>
          <details class="mt-xs"><summary>Xem cách viết gợi ý</summary><p class="mt-xs">${esc(example)}</p></details>
        </div>
        <div class="question-card">
          <div class="q-title">🎙️ Nói tự luyện</div>
          <p>${esc(speak)}</p>
          <details class="mt-xs"><summary>Tự kiểm tra đáp án Nghe và Đọc</summary><p class="mt-xs">${esc(key)}</p></details>
        </div>`;
      document.getElementById("class-practice-draft")?.addEventListener("input", (e) => {
        sessionStorage.setItem(draftKey, e.target.value);
      });
      showClasses();
    } catch (e) { showToast(e.message); }
    return;
  }
  if (id.startsWith("grammar:")) {
    const lesson = id.slice(8);
    selectedLevel.grammar = topicGroups.grammar.find(group => group[2].includes(lesson))?.[0] || "A1";
    state.activeGrammarId = lesson; state.grammarMode = "theory"; openRoadmapTrack("grammar");
  } else {
    openWeekLesson(id);
  }
}

function classScores(scores) {
  return Object.entries(scores).map(([skill, s]) => `<li><b>${classSkills[skill]} · ${s.score}/100</b> — ${esc(s.tip)}</li>`).join("");
}

function drawClasses() {
  if (!classData) return;
  const {state: s, classes} = classData;
  const assigned = s.level, skills = Object.keys(classSkills);
  const activeClass = assigned ? classes[assigned - 1] : null;
  const controls = skills.map(k => {
    const done = s.scores[k], all = skills.every(j => s.scores[j]);
    const weak = skills.some(j => s.scores[j]?.score < 50);
    const locked = !!done && (!all || (weak && done.score >= 50));
    return `<button class="btn ${done ? "btn-ghost" : "btn-teal"}" ${locked ? "disabled" : ""} onclick="startClassTest('${k}')">${classSkills[k]} · ${done ? (locked ? "Đã lưu" : "Thi lại") : "Làm bài"}</button>`;
  }).join("");
  const assessment = `<div class="class-assess">
    <div class="card-head" style="margin-bottom:8px;">
      <div>
        <h3>${assigned ? "Kiểm tra cuối Lớp " + assigned + (activeClass ? " (" + esc(activeClass.band) + ")" : "") : "Bài xếp lớp đầu vào (Band 0 → 5.5)"}</h3>
      </div>
      ${activeClass ? `<span class="class-band-pill">Mục tiêu lên lớp: ≥ 70/100</span>` : ""}
    </div>
    <p>${assigned ? "Đạt trung bình từ 70/100 và mỗi kỹ năng từ 50/100 để mở lớp tiếp theo. Khi thi lại, hệ thống giữ điểm cao hơn." : "Khoảng 15–20 phút cho bốn phần ngắn (0–20đ: Lớp 1 · 20–40đ: Lớp 2 · 40–65đ: Lớp 3 · ≥80đ: Lớp 4). Nếu mới bắt đầu, hãy bấm “Em chưa làm được” để vào thẳng Lớp 1."}</p>
    <div class="btn-group">${controls}</div>
    ${Object.keys(s.scores).length ? `<ul class="class-score-list">${classScores(s.scores)}</ul>` : ""}
    ${assigned && Object.values(s.scores).some(x => x.score < 70) ? `<button class="btn btn-ghost mt-sm" onclick="courseLesson('practice',${assigned})">Ôn theo kỹ năng trước khi thi lại</button>` : ""}
  </div>`;

  classroom().innerHTML = `
    <div class="class-header-bar">
      <div>
        <div class="eyebrow mint">CHƯƠNG TRÌNH BỐN LỚP THEO TRÌNH ĐỘ BAND</div>
        <h2>${s.complete ? "Đã hoàn thành cả 4 lớp (Band 5.0–5.5+)" : activeClass ? `Lớp ${assigned} · ${esc(activeClass.name)}` : "Tìm lớp và Band phù hợp với bạn"}</h2>
      </div>
      <div class="class-header-pills">
        ${activeClass ? `<span class="class-band-pill">Trình độ lớp: ${esc(activeClass.band)}</span>` : `<span class="class-band-pill">Lộ trình Band 0 → 5.5</span>`}
      </div>
    </div>
    ${!assigned ? assessment : ""}
    <div class="class-band-bar">
      <span><strong>Thang Band 4 lớp:</strong></span>
      ${classes.map((c, idx) => `<span class="class-mini-chip ${idx + 1 === assigned ? "active" : ""}">Lớp ${idx + 1}: ${esc(c.band)}</span>`).join("")}
    </div>
    <details class="class-guide-box" ${!assigned ? "open" : ""}>
      <summary>Chưa biết mình hợp lớp Band nào? Xem bảng gợi ý nhanh</summary>
      <div class="class-guide-grid">
        ${classBandGuide.map(([clsName, band, desc]) => `
          <div class="class-guide-item">
            <strong>${esc(clsName)} · <span class="class-guide-band">${esc(band)}</span></strong>
            <p>${esc(desc)}</p>
          </div>
        `).join("")}
      </div>
    </details>
    <p class="muted"><strong>Điều kiện qua mỗi lớp:</strong> trung bình 4 kỹ năng từ <b>70/100</b>, không kỹ năng nào dưới <b>50/100</b>.</p>
    <div class="class-list">${classes.map((c, i) => {
      const n = i + 1, locked = n > assigned, active = n === assigned && !s.complete;
      const done = assigned > n || s.complete;
      const statusLabel = locked ? "Đang khóa" : active ? "Đang học" : done ? "Đã đạt · Ôn lại" : "Ôn lại";
      const statusCls = locked ? "locked" : active ? "active" : "done";
      return `<details class="class-row ${statusCls}" ${active ? "open" : ""}>
        <summary>
          <div class="class-summary-top">
            <strong>Lớp ${n} · ${esc(c.name)}</strong>
            <span class="class-band-pill">${esc(c.band)}</span>
            <span class="class-state-pill ${statusCls}">${statusLabel}</span>
          </div>
          <small class="class-summary-goal">${esc(c.goal)}</small>
        </summary>
        <div class="class-units-wrap">
          ${c.lessons.map(([id, label], j) => `<div class="class-unit"><span>${esc(label)}</span>
            <div class="btn-group">
              ${!locked ? `<button class="btn btn-sm btn-ghost" onclick="courseLesson('${id}',${n})">Mở bài →</button>` : ""}
              ${active ? `<button class="btn btn-sm ${s.lessons.includes(j) ? "btn-teal" : "btn-ghost"}" ${s.lessons.includes(j) ? "disabled" : ""} onclick="finishClassLesson(${j})">${s.lessons.includes(j) ? "✓ Đã học" : "Đánh dấu đã học"}</button>` : ""}
            </div>
          </div>`).join("")}
          ${!locked && c.additional?.length ? `<details class="class-extra-details"><summary>Học thêm theo chủ đề · ${c.additional.length} bài mở rộng</summary>
          ${c.additional.map(([id, kind, title]) => `<div class="class-unit"><span><strong>${esc(kind)}</strong> · ${esc(title)}</span><button class="btn btn-sm btn-ghost" onclick="courseLesson('${id}',${n})">Mở bài →</button></div>`).join("")}</details>` : ""}
          ${active ? (s.lessons.length === c.lessons.length ? assessment : `<div class="honesty-note">Đã học <strong>${s.lessons.length}/${c.lessons.length}</strong> bài cốt lõi. Hoàn tất hết để mở bài kiểm tra cuối lớp ${n} (${esc(c.band)}).</div>`) : ""}
        </div>
      </details>`;
    }).join("")}</div>
    ${s.history.length ? `<details class="class-history"><summary>Kết quả xếp lớp và lên lớp (${s.history.length})</summary>${s.history.map(h => {
      const targetBand = classes[(h.placed || 1) - 1]?.band || "";
      const lvlBand = h.level ? (classes[h.level - 1]?.band || "") : "";
      return `<div class="class-history-item"><h4>${h.level ? `Cuối Lớp ${h.level} (${esc(lvlBand)})` : `Xếp lớp đầu vào → Vào Lớp ${h.placed} (${esc(targetBand)})`} · ${h.average}/100</h4><ul>${classScores(h.scores)}</ul></div>`;
    }).join("")}</details>` : ""}`;
}

async function finishClassLesson(j) {
  try {
    classData.state = await api(`/api/classes/${classData.state.level}/lessons/${j}`, {method:"POST"});
    drawClasses();
  } catch (e) { showToast(e.message); }
}

async function startClassTest(skill) {
  if (!state.auth.authenticated) return openAuthModal("login");
  const level = classData.state.level;
  const cls = level ? classData.classes[level - 1] : null;
  try {
    const ex = await api(`/api/classes/${level}/test/${skill}`);
    endClassQuestion();
    classPage = {skill, level, ex};
    const needsAi = (skill === "writing" || skill === "speaking") && state.dashboard && !state.dashboard.has_api_key;
    const aiNote = needsAi
      ? `<div class="honesty-note">Lưu ý: Máy chủ hiện chưa có Gemini API Key nên chấm tự động phần ${classSkills[skill]} sẽ báo lỗi thiếu key${!level ? " (ở bài xếp lớp đầu vào bạn có thể bấm “Em chưa làm được” nếu muốn vào thẳng Lớp 1)" : ""}.</div>`
      : "";
    const input = ex.questions ? `
      ${skill === "listening"
        ? `<div class="audio-bar">
             <button type="button" class="btn btn-mint btn-sm" onclick="playClassListening(0.92)">🔊 Nghe đoạn tiếng Anh (1.0x)</button>
             <button type="button" class="btn btn-ghost btn-sm" onclick="playClassListening(0.78)">🐢 Nghe chậm (0.8x)</button>
             <button type="button" class="btn btn-ghost btn-sm" onclick="stopBrowserSpeech()">⏹ Dừng</button>
           </div>`
        : `<blockquote class="passage-box">${esc(ex.source)}</blockquote>`}
      ${ex.questions.map((q, i) => `
        <fieldset class="question-card">
          <legend>${i + 1}. ${esc(q.text)}</legend>
          ${q.options.map((v, j) => `
            <label class="option-label">
              <input type="radio" required name="q${i}" value="${j}" />
              <span>${esc(v)}</span>
            </label>
          `).join("")}
        </fieldset>
      `).join("")}` : `
      <p class="q-title">${esc(ex.prompt)}</p>
      ${aiNote}
      ${skill === "writing"
        ? `<textarea required maxlength="4000" aria-label="Bài viết tiếng Anh" rows="6" placeholder="Viết bài tiếng Anh của bạn tại đây..."></textarea>`
        : `<div class="recorder-box">
             <span class="rec-dot" id="class-rec-dot"></span>
             <button class="btn btn-coral btn-sm" type="button" id="class-mic" onclick="classMic()">🎙️ Ghi âm bài nói</button>
             <span class="muted">Hoặc chọn tệp âm thanh từ máy (tối đa 8 MB)</span>
           </div>
           <label class="mt-sm">Tệp âm thanh dự phòng (nếu không dùng micro)
             <input type="file" accept="audio/*" id="class-file" />
           </label>
           <div id="class-playback" class="mt-sm"></div>`}`;

    classroom().innerHTML = `
      <div class="card-head">
        <div>
          <button class="btn btn-sm btn-ghost" onclick="endClassQuestion();drawClasses()">← Về lớp học</button>
          <h2 class="mt-xs">${level ? `Kiểm tra cuối Lớp ${level}` : "Xếp lớp đầu vào"} · ${classSkills[skill]}</h2>
        </div>
        ${cls ? `<span class="class-band-pill">${esc(cls.band)}</span>` : `<span class="class-band-pill">Band 0 → 5.5</span>`}
      </div>
      <form id="class-form">
        ${input}
        <div class="btn-group mt-sm">
          <button class="btn btn-mint" type="submit">Nộp phần ${classSkills[skill]}</button>
          ${level ? "" : `<button type="button" class="btn btn-ghost" onclick="submitClassTest(true)">Em chưa làm được</button>`}
        </div>
        <p role="status" class="muted mt-xs" id="class-message"></p>
      </form>`;
    document.getElementById("class-form").onsubmit = e => { e.preventDefault(); submitClassTest(false); };
    document.getElementById("class-file")?.addEventListener("change", () => {
      classClip = null;
      document.getElementById("class-playback").replaceChildren();
    });
    showClasses();
  } catch (e) { showToast(e.message); }
}

function playClassListening(rate = 0.91) {
  if (!window.speechSynthesis) return showToast("Trình duyệt này chưa hỗ trợ đọc tiếng Anh. Hãy mở bằng trình duyệt hỗ trợ âm thanh.");
  speechSynthesis.cancel();
  const voice = new SpeechSynthesisUtterance(classPage.ex.source);
  voice.lang = "en-GB";
  voice.rate = rate;
  speechSynthesis.speak(voice);
}

async function classMic() {
  const page = classPage, button = document.getElementById("class-mic"), dot = document.getElementById("class-rec-dot");
  if (classRecording?.state === "recording") { classRecording.stop(); return; }
  let stream;
  try {
    button.disabled = true;
    stream = await navigator.mediaDevices.getUserMedia({audio:true});
    if (classPage !== page) { stream.getTracks().forEach(t => t.stop()); return; }
    const recorder = new MediaRecorder(stream), chunks = [];
    classRecording = recorder;
    recorder.ondataavailable = e => { if (e.data.size) chunks.push(e.data); };
    recorder.onstop = () => {
      stream.getTracks().forEach(t => t.stop());
      dot?.classList.remove("live");
      if (classPage !== page) return;
      classClip = new Blob(chunks, {type: recorder.mimeType || "audio/webm"});
      if (classClipUrl) URL.revokeObjectURL(classClipUrl);
      classClipUrl = URL.createObjectURL(classClip);
      const fileInput = document.getElementById("class-file");
      if (fileInput) fileInput.value = "";
      const box = document.createElement("div");
      box.className = "self-audio-box";
      box.innerHTML = "<strong>🎧 Giọng ghi âm của bạn:</strong>";
      const audio = document.createElement("audio");
      audio.controls = true;
      audio.src = classClipUrl;
      box.appendChild(audio);
      document.getElementById("class-playback").replaceChildren(box);
      button.textContent = "🎙️ Ghi âm lại";
    };
    recorder.start();
    dot?.classList.add("live");
    button.textContent = "⏹ Dừng ghi âm";
  } catch (e) {
    stream?.getTracks().forEach(t => t.stop());
    showToast("Không mở được micro. Bạn có thể chọn tệp âm thanh.");
  } finally {
    button.disabled = false;
  }
}

async function submitClassTest(skip) {
  const page = classPage;
  if (!page || page.saving) return;
  const {level, skill, ex} = page;
  const form = document.getElementById("class-form");
  const msg = document.getElementById("class-message");
  const body = new FormData();
  body.set("version", ex.version);
  body.set("skip", skip);
  if (!skip) {
    if (ex.questions) {
      body.set("answer", JSON.stringify(ex.questions.map((q, i) => q.options[new FormData(form).get("q" + i)])));
    } else if (skill === "writing") {
      body.set("answer", form.querySelector("textarea").value);
    } else {
      if (classRecording?.state === "recording") { msg.textContent = "Dừng ghi âm trước khi nộp."; return; }
      const audio = classClip || document.getElementById("class-file").files[0];
      if (!audio || audio.size > 8 * 1024 * 1024) { msg.textContent = "Hãy ghi âm hoặc chọn tệp dưới 8 MB."; return; }
      body.set("audio", audio, "answer");
    }
  }
  page.saving = true;
  msg.textContent = "Đang chấm và lưu kết quả…";
  try {
    const result = await api(`/api/classes/${level}/test/${skill}`, {method:"POST", body});
    if (classPage !== page) { loadClasses(); return; }
    classData.state = result;
    endClassQuestion();
    drawClasses();
    showClasses();
    showToast(result.complete ? "Bạn đã hoàn thành cả bốn lớp!" : result.level !== level ? "Đã mở Lớp " + result.level : "Đã lưu điểm " + classSkills[skill]);
  } catch (e) {
    msg.textContent = e.message;
  } finally {
    page.saving = false;
  }
}
