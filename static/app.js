/* IELTS Studio v4 — Complete Frontend Controller */

const state = {
  view: "home",
  auth: { authenticated: false, publicMode: false, user: null, aiUsage: null },
  authTab: "login",
  dashboard: null,
  curriculum: null,
  roadmapTrack: "grammar", // grammar | vocab | pronunciation | microskills | drills
  activeGrammarId: "ms-29",
  grammarMode: "theory", // theory | quiz | production
  grammarTier: "all", // all | easy | medium | hard
  grammarQuizScore: {}, // { lessonId: { qIdx: bool } }
  activeVocabTopicId: "vt-daily-16",
  vocabMode: "cards", // cards | match | quiz | dictation
  paraphraseMatch: null,
  activePronId: "pr-01",
  pronView: "lesson", // lesson | part1_drills
  activeMicroId: "ms-01",
  drillsSub: "error_fix", // error_fix | collocations | translate | dictation
  // Active-Recall Flashcard Player state (shared by Topic Vocab & SRS Review)
  fc: {
    deck: [],
    index: 0,
    flipped: false,
    answered: false,
    frontLang: "en", // en | vi
    hintLevel: 0,
    source: "topic", // topic | srs
  },
  // SRS Review
  reviewItems: [],
  reviewFilter: "all",
  // Bank & Exam Room
  bankItems: [],
  bankStats: null,
  bankFilter: "all",
  bankLevelFilter: "all",
  activeListening: null,
  activeReading: null,
  // AI Tools
  activeTool: "writing2",
  writingData: { taskType: "Task 2", title: "", prompt: "", tips: [], vocab: [], bankSource: "" },
  speakingData: null,
  lastUserAudioUrl: null,
  lastUserAudioBlob: null,
  lastUserAudioFilename: "speaking.webm",
  placementData: null,
  placementStep: 1,
  placementAnswers: { listening: {}, reading: {}, writing: "", speaking: "" },
  // Timers & Recording & Audio polling
  writingTimer: null,
  writingSec: 40 * 60,
  speakingTimer: null,
  mediaRecorder: null,
  audioChunks: [],
  recordingTarget: null,
  audioPolls: {},
  notesTimer: null,
};

// ------------------------------------------------------------------ Utilities

function esc(str) {
  return String(str ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function showLoading(msg = "Gia sư Gemini đang xử lý...") {
  document.getElementById("loading-text").textContent = msg;
  document.getElementById("loading-overlay").classList.remove("hidden");
}

function hideLoading() {
  document.getElementById("loading-overlay").classList.add("hidden");
}

function showToast(msg) {
  const t = document.getElementById("toast");
  t.textContent = msg;
  t.classList.remove("hidden");
  clearTimeout(t._tid);
  t._tid = setTimeout(() => t.classList.add("hidden"), 3400);
}

function openModal(id) { document.getElementById(id)?.classList.remove("hidden"); }
function closeModal(id) { document.getElementById(id)?.classList.add("hidden"); }

async function api(url, opts = {}) {
  const res = await fetch(url, opts);
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    if (res.status === 401 && !url.startsWith("/api/auth/")) {
      openAuthModal("register", data.detail || "Tạo tài khoản miễn phí trong 5 giây để lưu tiến độ & dùng AI!");
    }
    throw new Error(data.detail || `Lỗi máy chủ (${res.status})`);
  }
  return data;
}

function starsHtml(n) {
  const v = Math.max(0, Math.min(3, Number(n || 0)));
  return `<span class="stars-text">${"★".repeat(v)}${"☆".repeat(3 - v)}</span>`;
}

// ------------------------------------------------------------------ Speech & Audio

function stopBrowserSpeech() {
  if ("speechSynthesis" in window) window.speechSynthesis.cancel();
}

function speakWithBrowser(text, rate = 0.94) {
  if (!("speechSynthesis" in window)) {
    showToast("Trình duyệt không hỗ trợ đọc giọng máy.");
    return;
  }
  window.speechSynthesis.cancel();
  const voices = window.speechSynthesis.getVoices();
  const en = voices.find((v) => v.lang === "en-GB") || voices.find((v) => v.lang.startsWith("en-")) || null;
  const parts = String(text).match(/[^.!?]+[.!?]*/g) || [String(text)];
  parts.forEach((p) => {
    const clean = p.trim();
    if (!clean) return;
    const u = new SpeechSynthesisUtterance(clean);
    u.lang = en ? en.lang : "en-GB";
    if (en) u.voice = en;
    u.rate = rate;
    window.speechSynthesis.speak(u);
  });
}

function speakDialogueWithBrowser(turns) {
  if (!turns?.length) return;
  speakWithBrowser(turns.map((t) => t.text).join(" "), 0.92);
}

function setAudioSpeed(audioId, rate) {
  const el = document.getElementById(audioId);
  if (el) el.playbackRate = rate;
}

function stopAudioPoll(key) {
  if (state.audioPolls[key]) {
    clearInterval(state.audioPolls[key]);
    delete state.audioPolls[key];
  }
}

function startAudioPoll(key, bankId, onUpdate) {
  stopAudioPoll(key);
  if (!bankId) return;
  let tries = 0;
  state.audioPolls[key] = setInterval(async () => {
    tries++;
    try {
      const data = await api(`/api/bank/${bankId}/audio`);
      onUpdate(data);
      if (data.ready || (!data.pending && tries >= 2) || tries > 35) stopAudioPoll(key);
    } catch (_) {
      stopAudioPoll(key);
    }
  }, 2200);
}

// ------------------------------------------------------------------ Navigation & Views

function switchView(viewName) {
  if (viewName !== "classroom" && classPage) endClassQuestion();
  stopBrowserSpeech();
  if (viewName !== "exam" && typeof stopExamVoiceRecorder === "function") stopExamVoiceRecorder();
  state.view = viewName;
  document.querySelectorAll(".nav-tab").forEach((b) => b.classList.toggle("active", b.dataset.view === viewName));
  document.querySelectorAll(".view-section").forEach((s) => s.classList.toggle("active", s.id === `view-${viewName}`));
  window.scrollTo({ top: 0, behavior: "instant" });

  if (viewName === "classroom") { if (classData) drawClasses(); else loadClasses(); }
  if (viewName === "home") loadHome();
  if (viewName === "roadmap") loadCurriculum().then(renderRoadmap);
  if (viewName === "review") loadReviewHub();
  if (viewName === "bank") { showBankBrowser(); loadBank(); }
  if (viewName === "tools") renderActiveTool();
}

function openRoadmapTrack(track) {
  state.roadmapTrack = track;
  switchView("roadmap");
}

function openAiTool(toolName) {
  state.activeTool = toolName;
  switchView("tools");
}

// ------------------------------------------------------------------ 1. HOME VIEW

function buildPlantSvg(stageCode) {
  const lvl = Number(stageCode || 1);
  return `
    <svg viewBox="0 0 180 165" width="165" height="150" fill="none">
      <ellipse cx="90" cy="144" rx="56" ry="12" fill="#E6DFD2"/>
      <path d="M90 140 C90 ${lvl >= 2 ? 105 : 132}, 90 ${lvl >= 3 ? 66 : 118}, 90 ${lvl >= 4 ? 42 : 110}"
            stroke="#1F6640" stroke-width="${lvl >= 3 ? 5 : 4}" stroke-linecap="round"/>
      ${lvl === 1 ? `<ellipse cx="90" cy="134" rx="14" ry="10" fill="#D4891A"/>` : ""}
      ${lvl >= 2 ? `<path d="M90 112 C70 106, 62 92, 74 86 C86 82, 90 98, 90 112Z" fill="#2E7D52"/>` : ""}
      ${lvl >= 3 ? `<path d="M90 96 C112 90, 120 74, 108 68 C96 64, 90 82, 90 96Z" fill="#1F6640"/>` : ""}
      ${lvl >= 4 ? `<path d="M90 74 C66 64, 54 48, 70 42 C82 38, 90 58, 90 74Z" fill="#3D9464"/>` : ""}
      ${lvl >= 5 ? `<path d="M90 60 C116 50, 128 36, 112 30 C98 26, 90 46, 90 60Z" fill="#52AC7A"/>` : ""}
      ${lvl >= 6 ? `<circle cx="72" cy="54" r="7" fill="#D4891A"/><circle cx="110" cy="42" r="7" fill="#C53B32"/><circle cx="90" cy="28" r="8" fill="#D4891A"/>` : ""}
      <text x="90" y="160" text-anchor="middle" fill="#647387" font-size="11" font-weight="700">CHẶNG 0${lvl} / 06</text>
    </svg>
  `;
}

async function loadHome() {
  try {
    const data = await api("/api/dashboard");
    state.dashboard = data;
    const p = data.profile || {};
    const g = data.growth || { xp: 0, current: { code: "01", name: "Hạt giống", next_xp: 100, desc: "" }, percent: 0, stages: [] };

    const isAuthed = !!data.authenticated;
    const isAdmin = !!p.is_admin;
    state.auth = {
      authenticated: isAuthed,
      publicMode: !!data.public_mode,
      user: isAuthed ? p : null,
      aiUsage: data.ai_usage || null,
    };

    document.getElementById("nav-target-pill").textContent = `Mục tiêu ${Number(p.target_band || 5.5).toFixed(1)}`;
    loadClasses();
    const bankTotal = data.bank_stats?.total || 203;
    document.getElementById("nav-bank-count").textContent = bankTotal;
    const dueCount = data.stats?.vocab_due ?? Math.max(0, (data.stats?.vocab_total || 0) - (data.stats?.vocab_mastered || 0));
    document.getElementById("nav-review-count").textContent = dueCount;

    // Navbar account button vs login button
    const authBtn = document.getElementById("open-auth-btn");
    const setBtn = document.getElementById("open-settings-btn");
    const userLabel = document.getElementById("nav-user-label");
    if (authBtn && setBtn) {
      authBtn.classList.toggle("hidden", isAuthed);
      setBtn.classList.toggle("hidden", !isAuthed);
      if (isAuthed && userLabel) {
        const shortName = (p.name || p.username || "Tài khoản").slice(0, 16);
        userLabel.textContent = isAdmin ? `${shortName} (Admin)` : shortName;
      }
    }

    // Hide AI add-to-shared-bank button for non-admins in public mode
    const bankAddBtn = document.getElementById("btn-bank-add-modal");
    if (bankAddBtn) {
      bankAddBtn.classList.toggle("hidden", !!data.public_mode && !isAdmin);
    }

    // Contextual top banner: never expose API key warning to public learners!
    const strip = document.getElementById("api-alert-strip");
    const stripText = document.getElementById("alert-strip-text");
    const stripBtn = document.getElementById("alert-strip-btn");
    if (!isAuthed) {
      strip.classList.remove("hidden");
      stripText.textContent = "Học thử ở chế độ khách. Đăng ký để lưu tiến độ và dùng AI.";
      stripBtn.textContent = "Đăng ký";
      stripBtn.onclick = () => openAuthModal("register");
    } else if (isAdmin && !data.has_api_key) {
      strip.classList.remove("hidden");
      stripText.innerHTML = "⚠️ Chưa cấu hình <strong>Gemini API Key</strong> cho máy chủ. Hãy thêm key để bật chấm Writing/Speaking &amp; thu âm giọng bản xứ.";
      stripBtn.textContent = "Cài đặt Admin";
      stripBtn.onclick = openSettingsModal;
    } else {
      strip.classList.add("hidden");
    }

    // KPIs
    const c = data.counts || {};
    const grTotal = c.grammar_lessons || 16;
    const grQ = c.grammar_questions || 144;
    const grProd = c.grammar_production || 64;
    const vcTotal = c.vocab_cards || 340;
    const vcTopics = c.vocab_topics || 19;
    const bkTotal = c.bank_total || bankTotal;
    document.getElementById("kpi-grammar").textContent = `${grTotal + 10} bài`;
    document.getElementById("kpi-vocab").textContent = `${vcTotal} thẻ`;
    document.getElementById("kpi-bank").textContent = `${bkTotal} bài`;
    const bankCardCnt = document.getElementById("home-bank-card-count");
    if (bankCardCnt) bankCardCnt.textContent = bkTotal;
    const bankHeading = document.getElementById("bank-total-heading");
    if (bankHeading) bankHeading.textContent = bkTotal;

    // Growth card
    document.getElementById("growth-stage-title").textContent = `${g.current.code} ${g.current.name}`;
    document.getElementById("growth-stage-desc").textContent = g.current.desc || "";
    document.getElementById("growth-xp-label").textContent = `${g.xp} / ${g.current.next_xp} XP`;
    document.getElementById("growth-xp-bar").style.width = `${g.percent}%`;
    document.getElementById("home-streak-val").textContent = `${p.streak_days || 0} ngày`;
    document.getElementById("growth-plant-art").innerHTML = buildPlantSvg(g.current.code);

    document.getElementById("growth-stages-row").innerHTML = (g.stages || []).map((st) => {
      const cls = st.code === g.current.code ? "current" : (g.xp >= st.min_xp ? "reached" : "");
      return `<div class="stage-chip ${cls}"><div>${esc(st.code)}</div><div>${esc(st.name)}</div></div>`;
    }).join("");

    document.getElementById("weekly-strip").innerHTML = (data.weekly_activity || []).map((d) =>
      `<div class="day-pill ${d.active ? "active" : ""} ${d.is_today ? "today" : ""}" title="${esc(d.date)}">${d.active ? "✓" : esc(d.label)}</div>`
    ).join("");

    // Progress stats on curriculum cards
    const stars = data.lesson_stars || {};
    const grammarDone = Object.keys(stars).filter((k) => k.startsWith("gr-") && stars[k] > 0).length;
    const cardsRemembered = Object.values(data.card_memory || {}).filter((v) => v === "remembered").length;
    document.getElementById("home-grammar-stat").textContent = `10 bài căn bản · ${grammarDone}/${grTotal} chuyên đề đạt sao · ${grQ} quiz + ${grProd} bài viết câu`;
    document.getElementById("home-vocab-stat").textContent = `${cardsRemembered}/${vcTotal} thẻ đã nhớ · ${vcTopics} chủ đề`;

    // Skill bands
    document.getElementById("home-band-writing").textContent = `Writing: ${p.writing_band ? Number(p.writing_band).toFixed(1) : "—"}`;
    document.getElementById("home-band-speaking").textContent = `Speaking: ${p.speaking_band ? Number(p.speaking_band).toFixed(1) : "—"}`;
    document.getElementById("home-band-lr").textContent = `L: ${p.listening_band ? Number(p.listening_band).toFixed(1) : "—"} · R: ${p.reading_band ? Number(p.reading_band).toFixed(1) : "—"}`;
    document.getElementById("home-overall-pill").textContent = p.overall_band ? `Overall: Band ${Number(p.overall_band).toFixed(1)}` : "Overall: Chưa test";

    const diagEl = document.getElementById("home-diagnosis-box");
    const showDiagnosis = p.placement_completed && p.diagnosis_summary && planType(p.roadmap || []) === "personal";
    diagEl.classList.toggle("hidden", !showDiagnosis);
    diagEl.querySelector("p").textContent = showDiagnosis ? p.diagnosis_summary : "";
    renderHomeRoadmap(p.roadmap || []);
    renderBandChart(data.progress_series || [], Number(p.target_band || 5.5));
    renderRecentCompact(document.getElementById("home-recent-list"), data.recent_submissions || []);
  } catch (err) {
    showToast(err.message);
  }
}

function showWeeklyPlan() {
  switchView("home");
  document.getElementById("weekly-plan").scrollIntoView({block:"start"});
}

function renderBandChart(series, targetBand) {
  const box = document.getElementById("home-chart-box");
  if (!series.length) {
    box.innerHTML = `<div class="muted" style="text-align:center;">Chưa có điểm bài thi 4 kỹ năng.<br/>Làm bài trong Kho đề hoặc Công cụ AI để bắt đầu vẽ biểu đồ!</div>`;
    return;
  }
  const W = 500, H = 175, padL = 32, padR = 16, padT = 16, padB = 24;
  const minB = 3.0, maxB = 9.0;
  const xStep = series.length > 1 ? (W - padL - padR) / (series.length - 1) : 0;
  const yOf = (b) => padT + ((maxB - Math.max(minB, Math.min(maxB, b))) / (maxB - minB)) * (H - padT - padB);
  const pts = series.map((s, i) => ({
    x: series.length === 1 ? W / 2 : padL + i * xStep,
    y: yOf(Number(s.band_score)),
    band: Number(s.band_score),
    skill: s.skill,
  }));
  const poly = pts.map((p) => `${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(" ");
  const targetY = yOf(targetBand).toFixed(1);
  const grid = [4, 5, 6, 7, 8, 9].map((b) => {
    const y = yOf(b).toFixed(1);
    return `<line x1="${padL}" y1="${y}" x2="${W - padR}" y2="${y}" stroke="#E4DED2" stroke-width="1"/>
            <text x="4" y="${Number(y) + 4}" fill="#647387" font-size="10">${b}.0</text>`;
  }).join("");
  const dots = pts.map((p) => `
    <circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="4.5" fill="#162D4E" stroke="#FFFFFF" stroke-width="2">
      <title>${esc(p.skill.toUpperCase())}: Band ${p.band.toFixed(1)}</title>
    </circle>
    <text x="${p.x.toFixed(1)}" y="${(p.y - 8).toFixed(1)}" text-anchor="middle" fill="#162D4E" font-weight="700" font-size="10">${p.band.toFixed(1)}</text>
  `).join("");
  box.innerHTML = `
    <svg viewBox="0 0 ${W} ${H}" style="width:100%;height:175px;">
      ${grid}
      <line x1="${padL}" y1="${targetY}" x2="${W - padR}" y2="${targetY}" stroke="#C53B32" stroke-dasharray="5,4" stroke-width="1.5"/>
      <text x="${W - padR}" y="${Number(targetY) - 4}" text-anchor="end" fill="#C53B32" font-weight="700" font-size="10">Mục tiêu ${targetBand.toFixed(1)}</text>
      ${series.length > 1 ? `<polyline fill="none" stroke="#162D4E" stroke-width="2.5" points="${poly}"/>` : ""}
      ${dots}
    </svg>
  `;
}

function renderRecentCompact(el, items) {
  if (!items.length) {
    el.innerHTML = `<p class="muted">Chưa có bài chấm nào.</p>`;
    return;
  }
  el.innerHTML = items.slice(0, 5).map((it) => `
    <div class="bank-row clickable" onclick="openHistoryDetail(${it.id})">
      <div>
        <div style="font-weight:700;font-size:13.5px;">${esc(it.title)}</div>
        <div class="muted">${esc(it.skill.toUpperCase())} · ${esc(it.created_at)}</div>
      </div>
      <span class="status-pill mint">Band ${Number(it.band_score).toFixed(1)}</span>
    </div>
  `).join("");
}

// ------------------------------------------------------------------ 2. LỘ TRÌNH (CURRICULUM)

async function loadCurriculum(force = false) {
  if (state.curriculum && !force) return state.curriculum;
  state.curriculum = await api("/api/curriculum");
  return state.curriculum;
}

function renderRoadmap() {
  const cur = state.curriculum;
  if (!cur) return;
  document.querySelectorAll("#roadmap-track-switcher .pill-tab").forEach((b) =>
    b.classList.toggle("active", b.dataset.rtrack === state.roadmapTrack)
  );
  document.getElementById("roadmap-xp-pill").textContent = `${cur.growth?.xp || 0} XP · ${cur.growth?.current?.name || "Hạt giống"}`;

  if (state.roadmapTrack === "grammar") renderGrammarTrack();
  else if (state.roadmapTrack === "vocab") renderVocabTopicTrack();
  else if (state.roadmapTrack === "pronunciation") renderPronunciationTrack();
  else if (state.roadmapTrack === "microskills") renderMicroskillsTrack();
  else renderDrillsTrack();
}

document.querySelectorAll("#roadmap-track-switcher .pill-tab").forEach((btn) => {
  btn.addEventListener("click", () => {
    state.roadmapTrack = btn.dataset.rtrack;
    renderRoadmap();
  });
});

// ---- 2A. Deep Bento Grammar Track ----

function renderGrammarTrack() {
  const cur = state.curriculum;
  const lessons = learningItems("grammar");
  const stars = cur.lesson_stars || {};
  const active = lessons.find((l) => l.id === state.activeGrammarId) || lessons[0];
  if (!active) return;
  state.activeGrammarId = active.id;

  const sidebarHtml = lessons.map((ls,index) => {
    const st = stars[ls.id] || 0;
    const isAct = ls.id === active.id;
    const stageHeader = topicHeader(lessons,index);
    return `
      ${stageHeader}
      <button class="track-item ${isAct ? "active" : ""}" onclick="selectGrammarLesson('${esc(ls.id)}')">
        <span class="num-badge ${st >= 3 ? "mint" : (st > 0 ? "amber" : "coral")}">${index + 1}</span>
        <div class="track-item-meta">
          <div class="track-item-title">${esc(ls.short_title || ls.title.replace("Chặng 0 · ",""))}</div>
          <div class="track-item-sub"><span>${ls.workshop ? "Bài căn bản" : esc(ls.level)}</span>${ls.workshop ? "" : starsHtml(st)}</div>
        </div>
      </button>
    `;
  }).join("");

  if (active.workshop) {
    renderMicroskillsTrack(active, sidebarHtml);
    return;
  }
  const curStars = stars[active.id] || 0;
  const prodCount = (active.production || []).length;
  let bodyHtml = "";
  if (state.grammarMode === "theory") bodyHtml = buildGrammarTheoryHtml(active);
  else if (state.grammarMode === "quiz") bodyHtml = buildGrammarQuizHtml(active);
  else bodyHtml = buildGrammarProductionHtml(active);

  document.getElementById("roadmap-content").innerHTML = `
    ${levelPicker("grammar")}
    <div class="roadmap-layout">
      <aside class="track-sidebar">
        <div class="eyebrow mint" style="padding:4px 8px;">NGỮ PHÁP · ${lessons.length} BÀI</div>
        ${sidebarHtml}
      </aside>
      <div style="display:flex;flex-direction:column;gap:18px;">
        <div class="card">
          <div class="card-head" style="margin-bottom:10px;">
            <div>
              <div class="eyebrow mint">${esc(active.levelHint)} · ${esc(active.group)}</div>
              <h2>${esc(active.title)}</h2>
              <p class="muted">${esc(active.goal_vi)}</p>
            </div>
            <div style="text-align:right;">
              <div style="font-size:18px;">${starsHtml(curStars)}</div>
              <div class="muted">${curStars}/3 sao đạt được</div>
            </div>
          </div>
          <div class="pill-tabs">
            <button class="pill-tab ${state.grammarMode === "theory" ? "active" : ""}" onclick="setGrammarMode('theory')">📖 Kiến thức trọng tâm</button>
            <button class="pill-tab ${state.grammarMode === "quiz" ? "active" : ""}" onclick="setGrammarMode('quiz')">📝 Trắc nghiệm 3 mức (${(active.quiz || []).length} câu)</button>
            <button class="pill-tab ${state.grammarMode === "production" ? "active" : ""}" onclick="setGrammarMode('production')">✍️ Luyện viết &amp; Biến đổi câu (${prodCount} bài)</button>
          </div>
        </div>
        ${bodyHtml}
      </div>
    </div>
  `;
}

function selectGrammarLesson(id) {
  state.activeGrammarId = id;
  state.grammarMode = "theory";
  state.grammarTier = "all";
  renderGrammarTrack();
}

function setGrammarMode(mode) {
  state.grammarMode = mode;
  renderGrammarTrack();
}

function setGrammarTier(tier) {
  state.grammarTier = tier;
  renderGrammarTrack();
}

function buildGrammarTheoryHtml(ls) {
  const op = ls.opening_example || {};
  const ms = ls.main_structure || {};
  return `
    <div class="bento-2">
      <div class="card">
        <div class="eyebrow mint">TRỌNG TÂM BÀI HỌC</div>
        <p style="font-size:14.5px;color:var(--text-soft);">${esc(ls.summary_vi)}</p>
      </div>
      <div class="card-amber">
        <div class="eyebrow amber">VÍ DỤ MỞ ĐẦU</div>
        <div style="font-size:16px;font-weight:700;color:var(--text);margin-bottom:6px;">"${esc(op.en)}"</div>
        <div class="muted">${esc(op.vi)}</div>
        <div style="font-size:12.5px;color:#8a4f06;margin-top:6px;">💡 ${esc(op.note_vi)}</div>
        <div class="btn-group mt-sm">
          <button class="btn btn-sm btn-ghost" onclick="speakWithBrowser(${JSON.stringify(op.en || "").replaceAll('"', "&quot;")})">🔊 Nghe câu</button>
          <button class="btn btn-sm btn-teal" onclick="sendSentenceToReview(${JSON.stringify(op.en || "").replaceAll('"', "&quot;")}, ${JSON.stringify(op.vi || "").replaceAll('"', "&quot;")}, ${JSON.stringify(ls.short_title || "").replaceAll('"', "&quot;")})">+ Ôn tập</button>
        </div>
      </div>
    </div>

    <div class="card-teal">
      <div class="eyebrow mint">CẤU TRÚC CHÍNH</div>
      <h3 style="margin-bottom:10px;">${esc(ms.title)}</h3>
      <div class="formula-block">${esc(ms.pattern)}</div>
      <p class="muted mt-sm" style="color:#d4e2f3;">📌 ${esc(ms.note_vi)}</p>
    </div>

    <div class="card">
      <div class="eyebrow">PHÂN TÍCH TỪNG BƯỚC KHI VIẾT &amp; NÓI</div>
      <div class="bento-3 mt-sm">
        ${(ls.step_analysis || []).map((st) => `
          <div class="step-card">
            <div class="step-num">BƯỚC ${esc(st.step)}</div>
            <div style="font-weight:700;margin-bottom:4px;">${esc(st.title)}</div>
            <div class="muted">${esc(st.desc)}</div>
          </div>
        `).join("")}
      </div>
    </div>

    <div class="card">
      <div class="eyebrow">CHỨC NĂNG &amp; VÍ DỤ SONG NGỮ (Bấm "+ Ôn tập" để lưu mẫu câu)</div>
      <div class="mt-sm">
        ${(ls.formulas || []).map((f) => `
          <div class="example-row">
            <div>
              <span class="status-pill mint" style="font-size:11px;padding:3px 9px;">${esc(f.label)}</span>
              <span style="font-family:Consolas,monospace;color:var(--amber);font-size:13px;margin-left:8px;">${esc(f.pattern)}</span>
              <div style="font-size:15px;font-weight:700;color:var(--text);margin-top:6px;">${esc(f.example)}</div>
              <div class="muted">${esc(f.vi || "")} ${f.note_vi ? `· <em>${esc(f.note_vi)}</em>` : ""}</div>
            </div>
            <div class="btn-group" style="flex-shrink:0;">
              <button class="btn btn-sm btn-ghost" onclick="speakWithBrowser(${JSON.stringify(f.example).replaceAll('"', "&quot;")})">🔊</button>
              <button class="btn btn-sm btn-teal" onclick="sendSentenceToReview(${JSON.stringify(f.example).replaceAll('"', "&quot;")}, ${JSON.stringify(f.vi || f.note_vi || "").replaceAll('"', "&quot;")}, ${JSON.stringify(ls.short_title).replaceAll('"', "&quot;")})">+ Ôn tập</button>
            </div>
          </div>
        `).join("")}
      </div>
    </div>

    <div class="bento-2">
      <div class="card">
        <div class="eyebrow coral">LỖI THƯỜNG GẶP CẦN TRÁNH</div>
        ${(ls.common_mistakes || []).map((m) => `
          <div class="card-coral mt-sm">
            <div class="err-old">❌ ${esc(m.wrong)}</div>
            <div class="err-new">✅ ${esc(m.right)}</div>
            <div class="muted mt-xs">${esc(m.why_vi)}</div>
          </div>
        `).join("")}
      </div>
      <div class="card">
        <div class="eyebrow mint">CHECKLIST TỰ KIỂM TRA (TỰ ĐỘNG LƯU)</div>
        <p class="muted">Tích vào từng dòng sau khi bạn đã nắm chắc:</p>
        ${(ls.checklist_vi || []).map((c, cIdx) => {
          const checkedList = (state.curriculum?.grammar_checklists || {})[ls.id] || [];
          const isCk = checkedList.includes(cIdx);
          return `
            <label class="roadmap-task ${isCk ? "done" : ""}" style="margin:10px 0;">
              <input type="checkbox" ${isCk ? "checked" : ""} onchange="onToggleGrammarChecklist('${esc(ls.id)}', ${cIdx}, this.checked)" />
              <span>${esc(c)}</span>
            </label>
          `;
        }).join("")}
        <div class="btn-group mt-md">
          <button class="btn btn-mint" onclick="setGrammarMode('quiz')">Trắc nghiệm (${(ls.quiz || []).length} câu) →</button>
          <button class="btn btn-teal" onclick="setGrammarMode('production')">✍️ Luyện viết câu (${(ls.production || []).length} bài)</button>
        </div>
      </div>
    </div>
  `;
}

async function onToggleGrammarChecklist(lessonId, idx, checked) {
  try {
    const res = await api("/api/curriculum/checklist", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ lesson_id: lessonId, index: idx, checked }),
    });
    if (state.curriculum) state.curriculum.grammar_checklists = res.grammar_checklists;
    renderGrammarTrack();
  } catch (err) {
    showToast(err.message);
  }
}

function buildGrammarProductionHtml(ls) {
  const drills = ls.production || [];
  const doneSet = new Set(state.curriculum?.done_ids || []);
  const typeLabel = { fix: "🔧 Sửa lỗi câu", combine: "🔗 Ghép câu", rewrite: "🔄 Viết lại đồng nghĩa", translate: "🇻🇳→🇬🇧 Dịch ứng dụng" };
  if (!drills.length) {
    return `<div class="card"><p class="muted">Bài này chưa có bài luyện viết câu.</p></div>`;
  }
  return `
    <div class="card">
      <div class="card-head">
        <div>
          <h3>✍️ Luyện viết &amp; Biến đổi câu (Active Output)</h3>
          <p class="muted">Tự gõ câu hoàn chỉnh thay vì chỉ khoanh trắc nghiệm — bạn có thể tự kiểm tra nhanh miễn phí hoặc nhờ Gia sư AI sửa lỗi chi tiết.</p>
        </div>
      </div>
      ${drills.map((dr, idx) => {
        const pid = `gp_${ls.id}_${idx}`;
        return `
          <div class="question-card ${doneSet.has(pid) ? "ok" : ""}">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px;">
              <span class="status-pill ${dr.type === "fix" ? "coral" : (dr.type === "translate" ? "amber" : "mint")}">${typeLabel[dr.type] || "✍️ Luyện viết"} · Bài ${idx + 1}</span>
              ${doneSet.has(pid) ? `<span class="status-pill mint">✓ Đã đạt</span>` : ""}
            </div>
            <div class="q-title">${esc(dr.prompt_vi)}</div>
            ${dr.source_en ? `<div class="card-amber mt-xs" style="padding:10px 14px;font-weight:700;color:var(--text);">"${esc(dr.source_en)}"</div>` : ""}
            <div class="muted mt-xs">💡 Gợi ý: ${esc(dr.hint_vi || "")}</div>
            <textarea id="gpi_${esc(pid)}" rows="2" class="mt-sm" placeholder="Viết câu tiếng Anh hoàn chỉnh của bạn vào đây..."></textarea>
            <div class="btn-group mt-sm">
              <button class="btn btn-teal btn-sm" onclick="checkLocalProduction('gpi_${esc(pid)}', 'gpf_${esc(pid)}', ${JSON.stringify(dr.sample_en).replaceAll('"', "&quot;")}, ${JSON.stringify(dr.keywords || []).replaceAll('"', "&quot;")}, '${esc(pid)}')">✓ Kiểm tra nhanh &amp; Xem mẫu</button>
              <button class="btn btn-mint btn-sm" onclick="checkProductionWithAI('${esc(pid)}', 'gpi_${esc(pid)}', 'gpf_${esc(pid)}', ${JSON.stringify(dr.prompt_vi).replaceAll('"', "&quot;")}, ${JSON.stringify(dr.source_en || "").replaceAll('"', "&quot;")}, ${JSON.stringify(dr.sample_en).replaceAll('"', "&quot;")}, ${JSON.stringify(ls.title).replaceAll('"', "&quot;")})">🤖 Gia sư AI chấm câu này</button>
              <button class="btn btn-ghost btn-sm" onclick="sendSentenceToReview(${JSON.stringify(dr.sample_en).replaceAll('"', "&quot;")}, ${JSON.stringify(dr.prompt_vi).replaceAll('"', "&quot;")}, ${JSON.stringify(ls.short_title || "Ngữ pháp").replaceAll('"', "&quot;")})">+ Ôn tập</button>
            </div>
            <div id="gpf_${esc(pid)}"></div>
          </div>
        `;
      }).join("")}
    </div>
  `;
}

function checkLocalProduction(inputId, fbId, sampleEn, keywords, markId) {
  const val = (document.getElementById(inputId)?.value || "").trim();
  if (!val) { showToast("Hãy tự viết thử câu tiếng Anh trước khi đối chiếu mẫu nhé!"); return; }
  const low = val.toLowerCase();
  const kws = Array.isArray(keywords) ? keywords : [];
  const hit = kws.filter((k) => low.includes(String(k).toLowerCase()));
  const enough = kws.length === 0 ? val.split(/\s+/).length >= 5 : hit.length >= Math.max(1, Math.ceil(kws.length * 0.5));
  document.getElementById(fbId).innerHTML = `
    <div class="drill-feedback ${enough ? "ok" : "wrong"}">
      <strong>${enough ? "Đã tìm thấy từ khóa. Hãy đối chiếu ngữ pháp và ý nghĩa với câu mẫu." : "🔎 Hãy đối chiếu lại các từ khóa trọng tâm bên dưới nhé!"}</strong>
      ${kws.length ? `<div class="muted mt-xs">Từ khóa mục tiêu khớp: <strong>${hit.length}/${kws.length}</strong> (${kws.map((k) => `<code>${esc(k)}</code>`).join(", ")})</div>` : ""}
      <div class="mt-xs">🌟 <strong>Câu mẫu tham khảo:</strong> ${esc(sampleEn)} <button class="btn btn-sm btn-ghost" style="margin-left:6px;" onclick="speakWithBrowser(${JSON.stringify(sampleEn).replaceAll('"', "&quot;")}, 0.92)">🔊</button></div>
    </div>
  `;
  if (enough && markId) markFoundationItem(markId);
}

async function checkProductionWithAI(itemId, inputId, fbId, promptVi, sourceEn, sampleEn, focusVi) {
  const val = (document.getElementById(inputId)?.value || "").trim();
  if (!val) { showToast("Hãy nhập câu tiếng Anh của bạn trước nhé!"); return; }
  try {
    showLoading("🤖 Gia sư AI đang chấm & sửa chi tiết...");
    const res = await api("/api/grammar/check-production", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ item_id: itemId, prompt_vi: promptVi, source_en: sourceEn, user_answer: val, sample_en: sampleEn, focus_vi: focusVi }),
    });
    hideLoading();
    if (res.done_ids && state.curriculum) state.curriculum.done_ids = res.done_ids;
    if (res.growth && state.curriculum) {
      state.curriculum.growth = res.growth;
      const xpPill = document.getElementById("roadmap-xp-pill");
      if (xpPill) xpPill.textContent = `${res.growth.xp} XP · ${res.growth.current.name}`;
    }
    document.getElementById(fbId).innerHTML = `
      <div class="drill-feedback ${res.is_good ? "ok" : "wrong"}">
        <strong>Điểm AI: ${Number(res.score_10).toFixed(1)}/10</strong> — ${esc(res.feedback_vi)}<br/>
        ✏️ <strong>Sửa từ câu bạn:</strong> ${esc(res.corrected)}<br/>
        🌟 <strong>Diễn đạt tự nhiên (5.5–6.5):</strong> ${esc(res.natural_55)}<br/>
        📌 <em>Mẹo: ${esc(res.grammar_tip_vi)}</em>
      </div>
    `;
  } catch (err) {
    hideLoading();
    showToast(err.message);
  }
}

function buildGrammarQuizHtml(ls) {
  const allQuiz = (ls.quiz || []).map((q, idx) => ({ ...q, _idx: idx }));
  const filtered = state.grammarTier === "all" ? allQuiz : allQuiz.filter((q) => q.tier === state.grammarTier);
  const scores = state.grammarQuizScore[ls.id] || {};
  const correctCount = Object.values(scores).filter(Boolean).length;
  const tierLabels = { easy: "Dễ ★☆☆", medium: "Vừa ★★☆", hard: "Khó ★★★" };

  return `
    <div class="card">
      <div class="card-head">
        <div class="pill-tabs">
          <button class="pill-tab ${state.grammarTier === "all" ? "active" : ""}" onclick="setGrammarTier('all')">Tất cả (${allQuiz.length})</button>
          <button class="pill-tab ${state.grammarTier === "easy" ? "active" : ""}" onclick="setGrammarTier('easy')">Dễ ★☆☆</button>
          <button class="pill-tab ${state.grammarTier === "medium" ? "active" : ""}" onclick="setGrammarTier('medium')">Vừa ★★☆</button>
          <button class="pill-tab ${state.grammarTier === "hard" ? "active" : ""}" onclick="setGrammarTier('hard')">Khó ★★★</button>
        </div>
        <span class="status-pill mint" id="gquiz-score-pill">Đúng: ${correctCount} / ${allQuiz.length}</span>
      </div>
      ${filtered.map((q) => `
        <div class="question-card" id="gqcard_${esc(ls.id)}_${q._idx}">
          <div style="display:flex;justify-content:space-between;gap:8px;margin-bottom:6px;">
            <span class="status-pill ${q.tier === "hard" ? "coral" : (q.tier === "medium" ? "amber" : "mint")}" style="font-size:11px;padding:2px 9px;">${tierLabels[q.tier] || q.tier}</span>
          </div>
          <div class="q-title">Câu ${q._idx + 1}: ${esc(q.q)}</div>
          ${q.options.map((opt) => `
            <label class="option-label">
              <input type="radio" name="gq_${esc(ls.id)}_${q._idx}" value="${esc(opt)}"
                onchange="onAnswerGrammarQuiz('${esc(ls.id)}', ${q._idx}, this.value)" />
              <span>${esc(opt)}</span>
            </label>
          `).join("")}
          <div id="gqf_${esc(ls.id)}_${q._idx}"></div>
        </div>
      `).join("")}
    </div>
  `;
}

async function onAnswerGrammarQuiz(lessonId, qIdx, picked) {
  const ls = (state.curriculum?.grammar_lessons || []).find((x) => x.id === lessonId);
  if (!ls) return;
  const q = ls.quiz[qIdx];
  const ok = picked === q.correct;
  const fb = document.getElementById(`gqf_${lessonId}_${qIdx}`);
  const card = document.getElementById(`gqcard_${lessonId}_${qIdx}`);
  if (card) { card.classList.toggle("ok", ok); card.classList.toggle("wrong", !ok); }
  if (fb) {
    fb.innerHTML = `<div class="drill-feedback ${ok ? "ok" : "wrong"}">${ok ? "✅ Chính xác!" : `❌ Đáp án đúng: <strong>${esc(q.correct)}</strong>`}<br/>💡 ${esc(q.explain_vi)}</div>`;
  }

  state.grammarQuizScore[lessonId] = state.grammarQuizScore[lessonId] || {};
  state.grammarQuizScore[lessonId][qIdx] = ok;
  const total = ls.quiz.length;
  const right = Object.values(state.grammarQuizScore[lessonId]).filter(Boolean).length;
  const pill = document.getElementById("gquiz-score-pill");
  if (pill) pill.textContent = `Đúng: ${right} / ${total}`;

  const earnedStars = right >= 8 ? 3 : (right >= 5 ? 2 : (right >= 3 ? 1 : 0));
  if (earnedStars > (state.curriculum.lesson_stars?.[lessonId] || 0)) {
    try {
      const res = await api("/api/curriculum/stars", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ lesson_id: lessonId, stars: earnedStars }),
      });
      state.curriculum.lesson_stars = res.lesson_stars;
      state.curriculum.growth = res.growth;
      document.getElementById("roadmap-xp-pill").textContent = `${res.growth.xp} XP · ${res.growth.current.name}`;
      showToast(`⭐ Chúc mừng! Bạn đạt ${earnedStars}/3 sao cho bài này (+XP)!`);
    } catch (_) {}
  }
}

async function refreshReviewBadge() {
  try {
    const v = await api("/api/vocab");
    const items = v.items || [];
    const due = items.filter((i) => i.is_due ?? !i.mastered).length;
    const badge = document.getElementById("nav-review-count");
    if (badge) badge.textContent = due;
  } catch (_) {}
}

async function sendSentenceToReview(en, vi, source) {
  try {
    await api("/api/vocab", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        word: en,
        meaning_vi: vi,
        pos_vi: "MẪU CÂU NGỮ PHÁP",
        source_skill: source || "Ngữ pháp",
        band_level: "5.5",
      }),
    });
    refreshReviewBadge();
    showToast("Đã thêm vào Bộ thẻ Ôn tập (+ Ôn tập)!");
  } catch (err) {
    showToast(err.message);
  }
}

// ---- 2B. Topic Vocabulary Track + Active-Recall Flashcard Player ----

function renderVocabTopicTrack() {
  const cur = state.curriculum;
  const topics = learningItems("vocab");
  const mem = cur.card_memory || {};
  const active = topics.find((t) => t.id === state.activeVocabTopicId) || topics[0];
  if (!active) return;
  state.activeVocabTopicId = active.id;

  const sidebarHtml = topics.map((tp,index) => {
    const remembered = (tp.cards || []).filter((c) => mem[c.id] === "remembered").length;
    const total = (tp.cards || []).length;
    return `
      ${topicHeader(topics,index)}
      <button class="track-item ${tp.id === active.id ? "active" : ""}" onclick="selectVocabTopic('${esc(tp.id)}')">
        <span class="num-badge ${esc(tp.accent || "mint")}">${index + 1}</span>
        <div class="track-item-meta">
          <div class="track-item-title">${esc(tp.title)}</div>
          <div class="track-item-sub"><span>${esc(tp.subtitle)}</span><span style="color:var(--mint);">${remembered}/${total} nhớ</span></div>
        </div>
      </button>
    `;
  }).join("");

  const remCount = (active.cards || []).filter((c) => mem[c.id] === "remembered").length;
  const pct = Math.round((remCount / Math.max(1, active.cards.length)) * 100);

  // Sync flashcard deck if needed
  if (state.vocabMode === "cards" && (state.fc.source !== "topic" || state.fc.topicId !== active.id)) {
    initFlashcardDeck(active.cards, "topic", active.id);
  }

  let mainBody = "";
  if (state.vocabMode === "cards") {
    mainBody = renderFlashcardPlayerHtml();
  } else if (state.vocabMode === "reverse") {
    mainBody = paraphrasePractice(active);
  } else if (state.vocabMode === "match") {
    mainBody = renderParaphraseMatchHtml(active);
  } else if (state.vocabMode === "quiz") {
    mainBody = renderTopicQuickQuizHtml(active);
  } else {
    mainBody = renderTopicDictationHtml(active);
  }

  const totalCardsAll = topics.reduce((acc, tp) => acc + (tp.cards || []).length, 0);

  document.getElementById("roadmap-content").innerHTML = `
    ${levelPicker("vocab")}
    <div class="roadmap-layout">
      <aside class="track-sidebar">
        <div class="eyebrow coral" style="padding:4px 8px;">${topics.length} CHỦ ĐỀ IELTS (${totalCardsAll} THẺ)</div>
        ${sidebarHtml}
      </aside>
      <div style="display:flex;flex-direction:column;gap:18px;">
        <div class="card">
          <div class="card-head" style="margin-bottom:10px;">
            <div>
              <div class="eyebrow ${esc(active.accent || "mint")}">${esc(active.levelHint)} · ${esc(active.subtitle.toUpperCase())}</div>
              <h2>${esc(active.title)}</h2>
              <p class="muted">${esc(active.desc_vi)}</p>
            </div>
            <span class="status-pill mint">${remCount} / ${active.cards.length} thẻ đã nhớ (${pct}%)</span>
          </div>
          <div class="bar-track" style="margin-bottom:14px;"><div class="bar-fill" style="width:${pct}%"></div></div>
          <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;">
            <div class="pill-tabs">
              <button class="pill-tab ${state.vocabMode === "cards" ? "active" : ""}" onclick="setVocabMode('cards')">1. Thẻ Active Recall (${active.cards.length})</button>
              <button class="pill-tab ${state.vocabMode === "match" ? "active" : ""}" onclick="setVocabMode('match')">2. Ghép Paraphrase 🔄</button>
              <button class="pill-tab ${state.vocabMode === "quiz" ? "active" : ""}" onclick="setVocabMode('quiz')">3. Trắc nghiệm đục lỗ</button>
              <button class="pill-tab ${state.vocabMode === "dictation" ? "active" : ""}" onclick="setVocabMode('dictation')">4. Nghe viết</button>
              <button class="pill-tab ${state.vocabMode === "reverse" ? "active" : ""}" onclick="setVocabMode('reverse')">5. Đoán từ qua diễn đạt</button>
            </div>
          </div>
        </div>
        ${mainBody}
      </div>
    </div>
  `;
}

function selectVocabTopic(topicId) {
  state.activeVocabTopicId = topicId;
  state.vocabMode = "cards";
  state.fc.topicId = null;
  state.paraphraseMatch = null;
  renderVocabTopicTrack();
}

function setVocabMode(mode) {
  state.vocabMode = mode;
  if (mode === "match") state.paraphraseMatch = null;
  renderVocabTopicTrack();
}

// ---- Paraphrase Matching Game ----

function _initParaphraseRound(topic) {
  const withPara = (topic.cards || []).filter((c) => Array.isArray(c.paraphrase) && c.paraphrase.length > 0);
  const picked = [...withPara].sort(() => 0.5 - Math.random()).slice(0, 6);
  const pairs = picked.map((c) => ({ id: c.id, left: c.term, right: c.paraphrase[0], meaning: c.meaning_vi }));
  const leftList = [...pairs].sort(() => 0.5 - Math.random());
  const rightList = [...pairs].sort(() => 0.5 - Math.random());
  state.paraphraseMatch = { topicId: topic.id, leftList, rightList, selectedLeft: null, matchedIds: [], wrongPair: null };
}

function renderParaphraseMatchHtml(topic) {
  if (!state.paraphraseMatch || state.paraphraseMatch.topicId !== topic.id) {
    _initParaphraseRound(topic);
  }
  const pm = state.paraphraseMatch;
  const doneCount = pm.matchedIds.length;
  const total = pm.leftList.length;
  return `
    <div class="card">
      <div class="card-head">
        <div>
          <h3>🔄 Ghép cặp Paraphrase — ${esc(topic.title)}</h3>
          <p class="muted">Chọn 1 từ bên trái rồi chọn cụm đồng nghĩa (Paraphrase) hay gặp trong đề IELTS Reading/Listening ở bên phải.</p>
        </div>
        <div class="btn-group">
          <span class="status-pill mint">Đã ghép: ${doneCount}/${total}</span>
          <button class="btn btn-sm btn-teal" onclick="restartParaphraseMatch()">🎲 Đổi bộ mới</button>
        </div>
      </div>
      ${doneCount === total && total > 0 ? `<div class="drill-feedback ok" style="margin-bottom:12px;">🎉 Xuất sắc! Bạn đã ghép đúng toàn bộ ${total}/${total} cặp Paraphrase của vòng này. Bấm <strong>Đổi bộ mới</strong> để luyện tiếp!</div>` : ""}
      <div class="match-grid">
        <div class="match-col">
          <div class="eyebrow mint">TỪ / CỤM TỪ CHỦ ĐỀ</div>
          ${pm.leftList.map((it) => {
            const matched = pm.matchedIds.includes(it.id);
            const selected = pm.selectedLeft === it.id;
            const wrong = pm.wrongPair?.left === it.id;
            return `<button class="match-btn ${matched ? "matched" : (wrong ? "wrong-flash" : (selected ? "selected" : ""))}" ${matched ? "disabled" : ""} onclick="pickParaLeft('${esc(it.id)}')">${matched ? "✓ " : ""}${esc(it.left)}</button>`;
          }).join("")}
        </div>
        <div class="match-col">
          <div class="eyebrow coral">PARAPHRASE / TỪ ĐỒNG NGHĨA TRONG ĐỀ</div>
          ${pm.rightList.map((it) => {
            const matched = pm.matchedIds.includes(it.id);
            const wrong = pm.wrongPair?.right === it.id;
            return `<button class="match-btn ${matched ? "matched" : (wrong ? "wrong-flash" : "")}" ${matched ? "disabled" : ""} onclick="pickParaRight('${esc(it.id)}')">${matched ? "✓ " : ""}${esc(it.right)} ${matched ? `<span style="font-weight:400;font-size:12px;">(${esc(it.meaning)})</span>` : ""}</button>`;
          }).join("")}
        </div>
      </div>
    </div>
  `;
}

function restartParaphraseMatch() {
  state.paraphraseMatch = null;
  renderVocabTopicTrack();
}

function pickParaLeft(id) {
  if (!state.paraphraseMatch) return;
  state.paraphraseMatch.selectedLeft = id;
  state.paraphraseMatch.wrongPair = null;
  renderVocabTopicTrack();
}

function pickParaRight(id) {
  const pm = state.paraphraseMatch;
  if (!pm || !pm.selectedLeft) { showToast("Hãy chọn 1 từ ở cột bên trái trước nhé!"); return; }
  if (pm.selectedLeft === id) {
    if (!pm.matchedIds.includes(id)) pm.matchedIds.push(id);
    pm.selectedLeft = null;
    pm.wrongPair = null;
    const hit = pm.leftList.find((x) => x.id === id);
    if (hit) speakWithBrowser(hit.left, 0.92);
    renderVocabTopicTrack();
  } else {
    pm.wrongPair = { left: pm.selectedLeft, right: id };
    renderVocabTopicTrack();
    setTimeout(() => {
      if (state.paraphraseMatch) {
        state.paraphraseMatch.wrongPair = null;
        renderVocabTopicTrack();
      }
    }, 650);
  }
}

// ---- Shared Active-Recall Flashcard Engine ----

function initFlashcardDeck(cards, source, topicId = null) {
  state.fc = {
    deck: cards.map((c) => ({
      id: c.id,
      term: c.term || c.word,
      ipa: c.ipa || "",
      pos_vi: c.pos_vi || "COLLOCATION",
      meaning_vi: c.meaning_vi || "",
      usage_vi: c.usage_vi || "",
      paraphrase: Array.isArray(c.paraphrase) ? c.paraphrase : [],
      word_family: c.word_family || "",
      interval_days: c.interval_days || 0,
      next_review_at: c.next_review_at || "",
      band: c.band || c.band_level || "5.5",
      examples: (c.examples && c.examples.length)
        ? c.examples
        : (c.example ? [{
            en: c.example,
            cloze: c.example.replace(new RegExp((c.term || c.word || "").replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "ig"), "•••"),
            vi: c.meaning_vi || "",
          }] : []),
    })),
    index: 0,
    flipped: false,
    answered: false,
    typedValue: "",
    typedCorrect: null,
    frontLang: "en",
    hintLevel: 0,
    source,
    topicId,
  };
}

function renderFlashcardPlayerHtml() {
  const fc = state.fc;
  if (!fc.deck.length) {
    return `<div class="card"><p class="muted">Không có thẻ nào trong bộ này.</p></div>`;
  }
  const card = fc.deck[fc.index];
  const pct = Math.round(((fc.index + 1) / fc.deck.length) * 100);
  const canRate = fc.flipped || fc.answered;

  let cardInner = "";
  if (!fc.flipped) {
    const showEn = fc.frontLang === "en";
    cardInner = `
      <div class="fc-card">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
          <span class="eyebrow coral" style="margin:0;">${esc(card.pos_vi)} · IELTS ${esc(card.band)}</span>
          <div class="btn-group">
            <button class="btn btn-sm btn-teal" onclick="speakWithBrowser(${JSON.stringify(card.term).replaceAll('"', "&quot;")}, 0.9)">🔊 Nghe</button>
            <button class="btn btn-sm btn-ghost" onclick="addCurrentCardToSrs()">+ Ôn tập</button>
            <button class="btn btn-sm btn-ghost" onclick="toggleFcLang()">Đảo mặt (${fc.frontLang === "en" ? "Anh" : "Việt"})</button>
          </div>
        </div>
        <div style="text-align:center;padding:18px 8px;cursor:pointer;" onclick="flipFlashcard()" title="Bấm vào thẻ hoặc nhấn phím Space để lật">
          <div class="fc-term">${esc(showEn ? card.term : card.meaning_vi)}</div>
          ${showEn && card.ipa ? `<div class="fc-ipa">${esc(card.ipa)}</div>` : ""}
          <p class="muted mt-md">Hãy thử nhớ nghĩa &amp; cách dùng rồi nhấn <kbd class="kbd-key">Space</kbd> hoặc bấm <strong>Lật thẻ</strong> để kiểm tra!</p>
        </div>
        <div style="display:flex;justify-content:center;">
          <button class="btn btn-mint btn-lg" onclick="flipFlashcard()">Lật thẻ &amp; Luyện gõ nhớ ↻ <span style="opacity:.82;font-size:12px;margin-left:4px;">(Space)</span></button>
        </div>
      </div>
    `;
  } else {
    const revealed = fc.answered;
    cardInner = `
      <div class="fc-card back-side">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
          <span class="eyebrow coral" style="margin:0;">NGHĨA · MẪU CÂU · GÕ NHỚ CHỦ ĐỘNG</span>
          <div class="btn-group">
            <button class="btn btn-sm btn-ghost" onclick="flipFlashcard()">↩ Mặt trước (Space)</button>
            <button class="btn btn-sm btn-ghost" onclick="addCurrentCardToSrs()">+ Ôn tập</button>
          </div>
        </div>

        <div>
          <h2 style="font-size:26px;color:var(--mint);margin-bottom:4px;">${esc(card.meaning_vi || "(Chưa có nghĩa tiếng Việt)")}</h2>
          ${card.usage_vi ? `<div class="fc-usage-bar mt-xs"><strong>CÁCH DÙNG:</strong> ${esc(card.usage_vi)}</div>` : ""}
          ${card.paraphrase?.length ? `<div class="paraphrase-row"><span class="muted" style="font-size:12px;font-weight:700;">🔄 PARAPHRASE:</span>${card.paraphrase.map((p) => `<span class="paraphrase-chip">${esc(p)}</span>`).join("")}</div>` : ""}
          ${card.word_family ? `<div class="word-family-bar"><strong>🧩 Word family:</strong> ${esc(card.word_family)}</div>` : ""}
        </div>

        <div>
          <div class="fc-typing-row">
            <input type="text" id="fc-type-input" value="${esc(fc.typedValue || "")}"
              placeholder="Gõ từ / cụm từ tiếng Anh rồi nhấn Enter (Esc để thoát ô gõ)..."
              onkeydown="if(event.key==='Enter'){checkFcTyping();}else if(event.key==='Escape'){this.blur();}" />
            <button class="btn btn-mint btn-sm" onclick="checkFcTyping()">Kiểm tra</button>
            <button class="btn btn-ghost btn-sm" onclick="giveFcHint()">Gợi ý</button>
            <button class="btn btn-teal btn-sm" onclick="revealFcAnswer()">Xem đáp án</button>
          </div>
          <div id="fc-type-feedback">
            ${fc.typedCorrect === true ? `<div class="drill-feedback ok">✅ Chuẩn xác: <strong>${esc(card.term)}</strong> ${esc(card.ipa)} <button class="btn btn-sm btn-ghost" style="margin-left:8px;" onclick="speakWithBrowser(${JSON.stringify(card.term).replaceAll('"', "&quot;")}, 0.9)">🔊 Nghe</button></div>` : ""}
            ${fc.typedCorrect === false ? `<div class="drill-feedback wrong">❌ Chưa khớp — thử bấm <strong>Gợi ý</strong> hoặc <strong>Xem đáp án</strong> nhé!</div>` : ""}
            ${fc.answered && fc.typedCorrect === null ? `<div class="drill-feedback ok">💡 Đáp án: <strong>${esc(card.term)}</strong> ${esc(card.ipa)} <button class="btn btn-sm btn-ghost" style="margin-left:8px;" onclick="speakWithBrowser(${JSON.stringify(card.term).replaceAll('"', "&quot;")}, 0.9)">🔊 Nghe</button></div>` : ""}
          </div>
        </div>

        <div>
          <div class="eyebrow">VÍ DỤ TRONG NGỮ CẢNH (${card.examples.length})</div>
          ${card.examples.map((ex, i) => `
            <div class="fc-cloze-card">
              <div style="display:flex;justify-content:space-between;gap:8px;align-items:center;">
                <div class="fc-cloze-en"><span style="color:var(--mint);margin-right:6px;">0${i + 1}</span>${esc(revealed ? ex.en : (ex.cloze || ex.en))}</div>
                ${revealed ? `<button class="btn btn-sm btn-ghost" onclick="speakWithBrowser(${JSON.stringify(ex.en).replaceAll('"', "&quot;")}, 0.92)">🔊</button>` : ""}
              </div>
              <div class="fc-cloze-vi">${esc(ex.vi)}</div>
            </div>
          `).join("")}
        </div>
      </div>
    `;
  }

  return `
    <div class="fc-shell">
      <div class="fc-top-bar">
        <span class="status-pill">Thẻ <strong>${fc.index + 1} / ${fc.deck.length}</strong></span>
        <div class="bar-track" style="flex:1;min-width:140px;"><div class="bar-fill" style="width:${pct}%"></div></div>
        <div class="btn-group">
          <button class="btn btn-sm btn-ghost" onclick="moveFc(-1)" ${fc.index === 0 ? "disabled" : ""}>← Trước</button>
          <button class="btn btn-sm btn-ghost" onclick="moveFc(1)" ${fc.index >= fc.deck.length - 1 ? "disabled" : ""}>Sau →</button>
        </div>
      </div>
      ${cardInner}
      <div class="fc-rate-bar">
        <button class="btn btn-coral btn-lg" onclick="rateFlashcard('need_review')" ${canRate ? "" : "disabled"}>Ôn lại (1)</button>
        <button class="btn btn-mint btn-lg" onclick="rateFlashcard('remembered')" ${canRate ? "" : "disabled"}>Đã nhớ (2)</button>
      </div>
      <p class="muted" style="text-align:center;margin-top:8px;font-size:12.5px;">
        ⌨️ <kbd class="kbd-key">Space</kbd> lật · <kbd class="kbd-key">←</kbd>/<kbd class="kbd-key">→</kbd> đổi thẻ · <kbd class="kbd-key">R</kbd> nghe · <kbd class="kbd-key">T</kbd> gõ · <kbd class="kbd-key">H</kbd> gợi ý · <kbd class="kbd-key">V</kbd> đáp án · <kbd class="kbd-key">1</kbd>/<kbd class="kbd-key">2</kbd> nhớ · <kbd class="kbd-key">?</kbd> xem tất cả
      </p>
    </div>
  `;
}

function rerenderActiveFcHost(focusTyping = false) {
  if (state.fc.source === "srs") {
    const mount = document.getElementById("srs-player-mount");
    if (mount) {
      mount.innerHTML = `
        <div class="card">
          <div class="card-head">
            <h3>🎯 Phiên ôn tập Active Recall</h3>
            <button class="btn btn-sm btn-ghost" onclick="closeSrsPlayer()">✕ Đóng phiên ôn</button>
          </div>
          ${renderFlashcardPlayerHtml()}
        </div>
      `;
    }
  } else {
    renderVocabTopicTrack();
  }
  if (focusTyping) {
    const inp = document.getElementById("fc-type-input");
    if (inp && state.fc.flipped && !state.fc.answered) inp.focus();
  }
}

function _isFlashcardPlayerActive() {
  if (!state.fc.deck.length) return false;
  if (document.querySelector(".modal:not(.hidden)")) return false;
  if (state.view === "roadmap" && state.roadmapTrack === "vocab" && state.vocabMode === "cards") return true;
  if (state.view === "review") {
    const mount = document.getElementById("srs-player-mount");
    if (mount && !mount.classList.contains("hidden")) return true;
  }
  return false;
}

function flipFlashcard() {
  state.fc.flipped = !state.fc.flipped;
  rerenderActiveFcHost();
}

function toggleFcLang() {
  state.fc.frontLang = state.fc.frontLang === "en" ? "vi" : "en";
  rerenderActiveFcHost();
}

function moveFc(delta) {
  const next = state.fc.index + delta;
  if (next < 0 || next >= state.fc.deck.length) return;
  state.fc.index = next;
  state.fc.flipped = false;
  state.fc.answered = false;
  state.fc.typedValue = "";
  state.fc.typedCorrect = null;
  state.fc.hintLevel = 0;
  rerenderActiveFcHost();
}

function checkFcTyping() {
  const card = state.fc.deck[state.fc.index];
  const inp = document.getElementById("fc-type-input");
  const val = (inp?.value || "").trim();
  state.fc.typedValue = val;
  const norm = (s) => s.toLowerCase().replace(/[^a-z0-9\s-]/g, "").replace(/\s+/g, " ").trim();
  const ok = norm(val) === norm(card.term);
  state.fc.typedCorrect = ok;
  if (ok) {
    state.fc.answered = true;
    speakWithBrowser(card.term, 0.9);
  }
  rerenderActiveFcHost(!ok);
}

function giveFcHint() {
  const card = state.fc.deck[state.fc.index];
  state.fc.hintLevel++;
  const words = card.term.split(" ");
  const hint = words.map((w) => w.slice(0, Math.min(w.length, state.fc.hintLevel + 1)) + "…").join(" ");
  showToast(`💡 Gợi ý: ${hint}`);
}

function revealFcAnswer() {
  const card = state.fc.deck[state.fc.index];
  state.fc.answered = true;
  state.fc.typedCorrect = null;
  speakWithBrowser(card.term, 0.9);
  rerenderActiveFcHost();
}

async function addCurrentCardToSrs() {
  const card = state.fc.deck[state.fc.index];
  if (!card) return;
  try {
    await api("/api/vocab", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        word: card.term,
        ipa: card.ipa,
        meaning_vi: card.meaning_vi,
        pos_vi: card.pos_vi,
        usage_vi: card.usage_vi,
        band_level: card.band,
        examples: card.examples,
        example: card.examples?.[0]?.en || "",
        source_skill: "Từ vựng chủ đề",
      }),
    });
    refreshReviewBadge();
    showToast(`Đã thêm "${card.term}" vào bộ Ôn tập!`);
  } catch (err) {
    showToast(err.message);
  }
}

async function rateFlashcard(status) {
  const card = state.fc.deck[state.fc.index];
  if (!card) return;
  try {
    let toastMsg = status === "remembered" ? "✓ Đã đánh dấu Đã nhớ (+10 XP)!" : "Đã đưa vào danh sách Cần ôn!";
    if (state.fc.source === "srs") {
      const srsRes = await api(`/api/vocab/${card.id}/review`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ remembered: status === "remembered" }),
      });
      if (srsRes.item && status === "remembered") {
        toastMsg = `✓ Đã nhớ (+10 XP)! Hẹn ôn lại sau ${srsRes.item.interval_days} ngày (${srsRes.item.next_review_at}).`;
      } else {
        toastMsg = "Đã đặt lịch ôn lại ngay hôm nay (bắt đầu lại chu kỳ ôn).";
      }
    } else {
      const res = await api("/api/curriculum/card-memory", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ card_id: card.id, status }),
      });
      state.curriculum.card_memory = res.card_memory;
      state.curriculum.growth = res.growth;
      if (status === "need_review") await addCurrentCardToSrs();
    }
    showToast(toastMsg);
    if (state.fc.index < state.fc.deck.length - 1) {
      moveFc(1);
    } else {
      showToast("🎉 Bạn đã hoàn thành hết bộ thẻ này!");
      if (state.fc.source === "srs") { closeSrsPlayer(); loadReviewHub(); }
      else renderVocabTopicTrack();
    }
  } catch (err) {
    showToast(err.message);
  }
}

function renderTopicQuickQuizHtml(topic) {
  const cards = topic.cards || [];
  return `
    <div class="card">
      <div class="card-head">
        <h3>📝 Kiểm tra nhanh chủ đề: ${esc(topic.title)}</h3>
        <span class="muted">Chọn cụm từ tiếng Anh khớp với câu đục lỗ</span>
      </div>
      ${cards.map((c, idx) => {
        const distractors = cards.filter((x) => x.id !== c.id).sort(() => 0.5 - Math.random()).slice(0, 3);
        const opts = [c.term, ...distractors.map((d) => d.term)].sort();
        const ex = c.examples[0] || { cloze: c.meaning_vi, vi: c.meaning_vi };
        return `
          <div class="question-card" id="tq_${esc(c.id)}">
            <div class="q-title">Câu ${idx + 1}: ${esc(ex.cloze)}</div>
            <div class="muted" style="margin-bottom:8px;">🇻🇳 ${esc(ex.vi)}</div>
            <div class="btn-group">
              ${opts.map((o) => `<button class="btn btn-sm btn-ghost" onclick="checkTopicQuiz('${esc(c.id)}', ${JSON.stringify(o).replaceAll('"', "&quot;")}, ${JSON.stringify(c.term).replaceAll('"', "&quot;")})">${esc(o)}</button>`).join("")}
            </div>
            <div id="tqf_${esc(c.id)}"></div>
          </div>
        `;
      }).join("")}
    </div>
  `;
}

function checkTopicQuiz(cid, picked, expected) {
  const ok = picked === expected;
  const el = document.getElementById(`tqf_${cid}`);
  const card = document.getElementById(`tq_${cid}`);
  if (card) { card.classList.toggle("ok", ok); card.classList.toggle("wrong", !ok); }
  if (el) el.innerHTML = `<div class="drill-feedback ${ok ? "ok" : "wrong"}">${ok ? "✅ Chính xác!" : `❌ Đáp án: <strong>${esc(expected)}</strong>`}</div>`;
}

function renderTopicDictationHtml(topic) {
  return `
    <div class="card">
      <div class="card-head">
        <h3>🎧 Nghe viết (Dictation) — ${esc(topic.title)}</h3>
        <span class="muted">Nghe câu mẫu tốc độ chậm hoặc chuẩn rồi gõ lại</span>
      </div>
      ${(topic.cards || []).slice(0, 6).map((c, idx) => {
        const ex = c.examples[0];
        return `
          <div class="question-card">
            <div class="btn-group" style="margin-bottom:8px;">
              <span class="status-pill">Câu ${idx + 1}</span>
              <button class="btn btn-mint btn-sm" onclick="speakWithBrowser(${JSON.stringify(ex.en).replaceAll('"', "&quot;")}, 0.80)">🐢 Nghe chậm (0.8x)</button>
              <button class="btn btn-teal btn-sm" onclick="speakWithBrowser(${JSON.stringify(ex.en).replaceAll('"', "&quot;")}, 1.0)">🔊 Nghe chuẩn</button>
            </div>
            <input type="text" id="tdic_${esc(c.id)}" placeholder="Gõ lại câu tiếng Anh bạn nghe được..." />
            <div class="btn-group mt-sm">
              <button class="btn btn-sm btn-mint" onclick="checkInlineDictation('tdic_${esc(c.id)}', 'tdicf_${esc(c.id)}', ${JSON.stringify(ex.en).replaceAll('"', "&quot;")}, ${JSON.stringify(ex.vi).replaceAll('"', "&quot;")})">✓ Kiểm tra từng chữ</button>
              <button class="btn btn-sm btn-ghost" onclick="revealInlineDictation('tdicf_${esc(c.id)}', ${JSON.stringify(ex.en).replaceAll('"', "&quot;")}, ${JSON.stringify(ex.vi).replaceAll('"', "&quot;")})">👁️ Xem đáp án</button>
            </div>
            <div id="tdicf_${esc(c.id)}"></div>
          </div>
        `;
      }).join("")}
    </div>
  `;
}

// ---- 2B2. Pronunciation & IPA + Part 1 Number/Spelling Drills Track ----

function renderPronunciationTrack() {
  const cur = state.curriculum;
  const lessons = cur.pronunciation_lessons || [];
  const drills = cur.part1_drills || [];
  const doneSet = new Set(cur.done_ids || []);
  const active = lessons.find((l) => l.id === state.activePronId) || lessons[0];
  if (!active) return;
  state.activePronId = active.id;

  const sidebarHtml = lessons.map((ls) => `
    <button class="track-item ${state.pronView === "lesson" && ls.id === active.id ? "active" : ""}" onclick="selectPronLesson('${esc(ls.id)}')">
      <span class="num-badge amber">${esc(ls.code)}</span>
      <div class="track-item-meta">
        <div class="track-item-title">${esc(ls.title)}</div>
        <div class="track-item-sub"><span>${(ls.pairs || []).length} cặp âm · ${(ls.quiz || []).length} quiz</span></div>
      </div>
    </button>
  `).join("");

  const p1Done = drills.filter((d) => doneSet.has(d.id)).length;
  const part1SidebarBtn = `
    <div class="stage-divider">LUYỆN NGHE MỎ ĐIỂM PART 1</div>
    <button class="track-item ${state.pronView === "part1_drills" ? "active" : ""}" onclick="openPart1Drills()">
      <span class="num-badge coral">20</span>
      <div class="track-item-meta">
        <div class="track-item-title">Số, Đánh vần &amp; Bẫy Part 1</div>
        <div class="track-item-sub"><span>${p1Done}/${drills.length} câu đạt</span></div>
      </div>
    </button>
  `;

  let bodyHtml = "";
  if (state.pronView === "part1_drills") {
    bodyHtml = `
      <div class="card">
        <div class="card-head">
          <div>
            <div class="eyebrow coral">LISTENING PART 1 SCORE MINE · 20 BÀI TẬP THỰC CHIẾN</div>
            <h2>Luyện nghe Số (-teen/-ty), Số điện thoại, Ngày tháng, Đánh vần &amp; Bẫy tự sửa lời</h2>
            <p class="muted">Ăn chắc 8–9/10 câu Part 1 là con đường nhanh nhất chạm mốc Band 5.0–5.5 Listening. Nghe kỹ cả câu trước khi chốt vì có bẫy tự sửa lời!</p>
          </div>
          <span class="status-pill mint">${p1Done}/${drills.length} hoàn thành</span>
        </div>
        ${drills.map((d, idx) => `
          <div class="question-card ${doneSet.has(d.id) ? "ok" : ""}" id="p1card_${esc(d.id)}">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:8px;">
              <span class="status-pill ${d.category.includes("Bẫy") ? "coral" : "amber"}">#${idx + 1} · ${esc(d.category)}</span>
              ${doneSet.has(d.id) ? `<span class="status-pill mint">✓ Đạt chuẩn</span>` : ""}
            </div>
            <div class="q-title">${esc(d.prompt_vi)}</div>
            <div class="btn-group" style="margin:8px 0;">
              <button class="btn btn-mint btn-sm" onclick="speakWithBrowser(${JSON.stringify(d.speak_text).replaceAll('"', "&quot;")}, 0.82)">🐢 Nghe chậm (0.82x)</button>
              <button class="btn btn-teal btn-sm" onclick="speakWithBrowser(${JSON.stringify(d.speak_text).replaceAll('"', "&quot;")}, 0.98)">🔊 Nghe chuẩn (1.0x)</button>
              <button class="btn btn-ghost btn-sm" onclick="stopBrowserSpeech()">⏹ Dừng</button>
            </div>
            <div class="fc-typing-row">
              <input type="text" id="p1in_${esc(d.id)}" placeholder="Gõ đáp án bạn nghe được rồi nhấn Enter..." onkeydown="if(event.key==='Enter'){checkPart1Drill('${esc(d.id)}');}" />
              <button class="btn btn-mint btn-sm" onclick="checkPart1Drill('${esc(d.id)}')">Kiểm tra</button>
              <button class="btn btn-ghost btn-sm" onclick="revealPart1Drill('${esc(d.id)}')">👁️ Xem đáp án</button>
            </div>
            <div id="p1fb_${esc(d.id)}"></div>
          </div>
        `).join("")}
      </div>
    `;
  } else {
    bodyHtml = `
      <div class="card">
        <div class="eyebrow amber">PHÁT ÂM &amp; IPA · BÀI ${esc(active.code)}</div>
        <h2>${esc(active.title)}</h2>
        <p class="muted">${esc(active.subtitle)} — ${esc(active.goal_vi)}</p>
        <div class="honesty-note">🎯 <strong>Tác động điểm thi:</strong> ${esc(active.band_impact)}</div>
      </div>

      <div class="card">
        <div class="eyebrow mint">QUY TẮC KHẨU HÌNH &amp; MẸO NHỚ NHANH</div>
        <div class="bento-2 mt-sm">
          ${(active.rules || []).map((r) => `
            <div class="step-card">
              <div style="font-weight:800;color:#162d4e;margin-bottom:6px;">${esc(r.title)}</div>
              <div class="muted" style="white-space:pre-line;">${esc(r.detail)}</div>
            </div>
          `).join("")}
        </div>
      </div>

      <div class="card">
        <div class="eyebrow coral">CẶP ÂM ĐỐI CHIẾU (BẤM VÀO TỪNG TỪ ĐỂ NGHE &amp; ĐỌC THEO)</div>
        <div class="pair-grid mt-sm">
          ${(active.pairs || []).map((p) => `
            <div class="pair-card">
              <div class="pair-vs">
                <div class="pair-side" onclick="speakWithBrowser(${JSON.stringify(p.a).replaceAll('"', "&quot;")}, 0.85)">
                  <div class="pair-word">🔊 ${esc(p.a)}</div>
                  <div class="pair-ipa">${esc(p.ipa_a)}</div>
                  <div class="pair-mean">${esc(p.meaning_a)}</div>
                </div>
                <span class="muted" style="font-weight:800;font-size:12px;">VS</span>
                <div class="pair-side" onclick="speakWithBrowser(${JSON.stringify(p.b).replaceAll('"', "&quot;")}, 0.85)">
                  <div class="pair-word">🔊 ${esc(p.b)}</div>
                  <div class="pair-ipa">${esc(p.ipa_b)}</div>
                  <div class="pair-mean">${esc(p.meaning_b)}</div>
                </div>
              </div>
              <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;padding-top:4px;border-top:1px dashed var(--border);">
                <span class="muted" style="font-size:12.5px;">"${esc(p.sentence)}"</span>
                <button class="btn btn-sm btn-ghost" onclick="speakWithBrowser(${JSON.stringify(p.sentence).replaceAll('"', "&quot;")}, 0.90)">🔊 Câu</button>
              </div>
            </div>
          `).join("")}
        </div>
      </div>

      <div class="card">
        <div class="card-head">
          <h3>🎧 Bài kiểm tra nhanh (${(active.quiz || []).length} câu)</h3>
          <button class="btn btn-sm btn-coral" onclick="openPart1Drills()">Luyện 20 câu nghe số &amp; đánh vần Part 1 →</button>
        </div>
        ${(active.quiz || []).map((q, idx) => `
          <div class="question-card" id="prq_${esc(active.id)}_${idx}">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:6px;flex-wrap:wrap;">
              <div class="q-title" style="margin:0;">Câu ${idx + 1}: ${esc(q.prompt)}</div>
              <button class="btn btn-sm btn-teal" onclick="speakWithBrowser(${JSON.stringify(q.speak_text).replaceAll('"', "&quot;")}, 0.88)">🔊 Nghe mẫu</button>
            </div>
            <div class="btn-group mt-xs">
              ${q.options.map((opt) => `<button class="btn btn-sm btn-ghost" onclick="checkPronQuiz('${esc(active.id)}', ${idx}, ${JSON.stringify(opt).replaceAll('"', "&quot;")})">${esc(opt)}</button>`).join("")}
            </div>
            <div id="prqf_${esc(active.id)}_${idx}"></div>
          </div>
        `).join("")}
      </div>
    `;
  }

  document.getElementById("roadmap-content").innerHTML = `
    <div class="roadmap-layout">
      <aside class="track-sidebar">
        <div class="eyebrow amber" style="padding:4px 8px;">PHÁT ÂM IPA &amp; NGHE NỀN (${lessons.length} BÀI)</div>
        ${sidebarHtml}
        ${part1SidebarBtn}
      </aside>
      <div style="display:flex;flex-direction:column;gap:18px;">
        ${bodyHtml}
      </div>
    </div>
  `;
}

function selectPronLesson(id) {
  state.activePronId = id;
  state.pronView = "lesson";
  renderPronunciationTrack();
}

function openPart1Drills() {
  state.pronView = "part1_drills";
  renderPronunciationTrack();
}

function checkPronQuiz(lessonId, idx, picked) {
  const ls = (state.curriculum?.pronunciation_lessons || []).find((x) => x.id === lessonId);
  if (!ls) return;
  const q = ls.quiz[idx];
  const ok = picked === q.answer;
  const card = document.getElementById(`prq_${lessonId}_${idx}`);
  if (card) { card.classList.toggle("ok", ok); card.classList.toggle("wrong", !ok); }
  const fb = document.getElementById(`prqf_${lessonId}_${idx}`);
  if (fb) fb.innerHTML = `<div class="drill-feedback ${ok ? "ok" : "wrong"}">${ok ? "✅ Chính xác!" : `❌ Đáp án đúng: <strong>${esc(q.answer)}</strong>`}<br/>💡 ${esc(q.explanation_vi)}</div>`;
}

function checkPart1Drill(id) {
  const d = (state.curriculum?.part1_drills || []).find((x) => x.id === id);
  if (!d) return;
  const raw = (document.getElementById(`p1in_${id}`)?.value || "").trim().toLowerCase().replace(/\s+/g, " ");
  if (!raw) { showToast("Hãy nghe rồi gõ đáp án trước nhé!"); return; }
  const accepted = (d.accepted || [d.answer]).map((a) => String(a).trim().toLowerCase().replace(/\s+/g, " "));
  const cleanDigits = (s) => s.replace(/[\s£$.,:-]/g, "");
  const ok = accepted.includes(raw) || accepted.some((a) => cleanDigits(a) === cleanDigits(raw) && cleanDigits(raw).length > 0);
  const card = document.getElementById(`p1card_${id}`);
  if (card) { card.classList.toggle("ok", ok); card.classList.toggle("wrong", !ok); }
  document.getElementById(`p1fb_${id}`).innerHTML = `
    <div class="drill-feedback ${ok ? "ok" : "wrong"}">
      ${ok ? `✅ Chính xác: <strong>${esc(d.answer)}</strong>` : `❌ Chưa khớp — Đáp án đúng: <strong>${esc(d.answer)}</strong>`}
      <div class="muted mt-xs">🔊 Transcript: "${esc(d.speak_text)}"</div>
      <div class="muted">💡 ${esc(d.tip_vi)}</div>
    </div>
  `;
  if (ok) markFoundationItem(id);
}

function revealPart1Drill(id) {
  const d = (state.curriculum?.part1_drills || []).find((x) => x.id === id);
  if (!d) return;
  document.getElementById(`p1fb_${id}`).innerHTML = `
    <div class="drill-feedback ok">
      <strong>Đáp án:</strong> ${esc(d.answer)}
      <div class="muted mt-xs">🔊 Transcript: "${esc(d.speak_text)}"</div>
      <div class="muted">💡 ${esc(d.tip_vi)}</div>
    </div>
  `;
}

// ---- 2B3. Micro-Skills Scaffolding Track (8 Lessons) ----

function startFoundation() {
  selectedLevel.grammar = "A1";
  state.activeGrammarId = "ms-29";
  openRoadmapTrack("grammar");
}

function renderMicroskillsTrack(foundation = null, grammarSidebar = "") {
  const cur = state.curriculum;
  const lessons = (cur.microskills_lessons || []).filter(item => item.skill !== "foundation");
  const doneSet = new Set(cur.done_ids || []);
  const active = foundation || lessons.find((l) => l.id === state.activeMicroId) || lessons[0];
  if (!active) return;
  if (!foundation) state.activeMicroId = active.id;

  const badgeColor = (sk) => (sk === "reading" ? "coral" : (sk === "listening" ? "amber" : "mint"));

  const sidebarHtml = lessons.map((ls) => `
    <button class="track-item ${ls.id === active.id ? "active" : ""}" onclick="selectMicroLesson('${esc(ls.id)}')">
      <span class="num-badge ${badgeColor(ls.skill)}">${esc(ls.code)}</span>
      <div class="track-item-meta">
        <div class="track-item-title">${esc(ls.title)}</div>
        <div class="track-item-sub"><span>${esc(ls.skill_label)}</span></div>
      </div>
    </button>
  `).join("");

  const cmp = active.comparison || {};
  document.getElementById("roadmap-content").innerHTML = `
    ${foundation ? levelPicker("grammar") : ""}
    <div class="roadmap-layout">
      <aside class="track-sidebar">
        <div class="eyebrow mint" style="padding:4px 8px;">${foundation ? "NGỮ PHÁP" : `KỸ NĂNG LÀM BÀI (${lessons.length} BÀI)`}</div>
        ${grammarSidebar || sidebarHtml}
      </aside>
      <div style="display:flex;flex-direction:column;gap:18px;">
        <div class="card">
          <div class="eyebrow ${badgeColor(active.skill)}">${foundation ? "NGỮ PHÁP CĂN BẢN" : esc(active.skill_label.toUpperCase())}</div>
          <h2>${esc(active.title.replace("Chặng 0 · ",""))}</h2>
          <p class="muted">${esc(active.subtitle)}</p>
          ${active.workshop ? "" : `<div class="card-amber mt-sm" style="font-size:13.5px;">🎯 <strong>Vì sao cần kỹ năng này trước khi làm đề:</strong> ${esc(active.why_vi)}</div>`}
        </div>

        ${active.workshop ? "" : `<div class="card">
          <div class="eyebrow mint">QUY TRÌNH 4 BƯỚC CẦM TAY CHỈ VIỆC</div>
          <div class="bento-2 mt-sm">
            ${(active.steps || []).map((st) => `
              <div class="step-card">
                <div style="font-weight:800;color:#162d4e;margin-bottom:6px;">${esc(st.step)}</div>
                <div class="muted" style="white-space:pre-line;">${esc(st.detail)}</div>
              </div>
            `).join("")}
          </div>
        </div>

        <div class="card">
          <div class="eyebrow coral">ĐỐI CHIẾU THỰC TẾ: BAND 4.5 (HAY MẮC) VS BAND 5.5–6.0+ (NÊN LÀM)</div>
          <div class="bento-2 mt-sm">
            <div class="card-coral">
              <div class="eyebrow coral" style="margin-bottom:6px;">❌ ${esc(cmp.bad_label || "Cách làm dễ mất điểm")}</div>
              <div style="white-space:pre-line;font-size:13.5px;">${esc(cmp.bad_text || "")}</div>
            </div>
            <div class="card" style="background:var(--emerald-bg);border-color:var(--emerald-border);padding:16px;">
              <div class="eyebrow mint" style="margin-bottom:6px;color:var(--emerald);">✅ ${esc(cmp.good_label || "Cách làm ăn điểm")}</div>
              <div style="white-space:pre-line;font-size:13.5px;color:#103923;">${esc(cmp.good_text || "")}</div>
            </div>
          </div>
          <div class="muted mt-sm">💡 <strong>Điểm khác biệt ăn tiền:</strong> ${esc(cmp.why_better_vi || "")}</div>
        </div>`}

        <div class="card">
          <div class="eyebrow">KIỂM TRA HIỂU CHIẾN THUẬT (${(active.quiz || []).length} CÂU)</div>
          ${(active.quiz || []).map((q, idx) => `
            <div class="question-card" id="msq_${esc(active.id)}_${idx}">
              <div class="q-title">Câu ${idx + 1}: ${esc(q.prompt)}</div>
              ${q.options.map((opt) => `
                <label class="option-label">
                  <input type="radio" name="ms_${esc(active.id)}_${idx}" value="${esc(opt)}" onchange="checkMicroQuiz('${esc(active.id)}', ${idx}, this.value)" />
                  <span>${esc(opt)}</span>
                </label>
              `).join("")}
              <div id="msqf_${esc(active.id)}_${idx}"></div>
            </div>
          `).join("")}
        </div>

        <div class="card">
          <div class="eyebrow mint">THỰC HÀNH ỨNG DỤNG NGAY (${(active.practice || []).length} BÀI NGẮN)</div>
          ${(active.practice || []).map((pr, idx) => {
            const pid = `msp_${active.id}_${idx}`;
            return `
              <div class="question-card ${doneSet.has(pid) ? "ok" : ""}">
                <div style="display:flex;justify-content:space-between;margin-bottom:6px;">
                  <span class="status-pill mint">Thực hành ${idx + 1}</span>
                  ${doneSet.has(pid) ? `<span class="status-pill mint">✓ Đã đạt</span>` : ""}
                </div>
                <div class="q-title">${esc(pr.prompt_vi)}</div>
                <div class="card-amber mt-xs" style="padding:10px 14px;font-size:13.5px;color:var(--text);">${esc(pr.source_en)}</div>
                <div class="muted mt-xs">💡 Gợi ý: ${esc(pr.hint_vi)}</div>
                <textarea id="mspi_${esc(pid)}" rows="3" class="mt-sm" placeholder="Viết phần thực hành tiếng Anh của bạn tại đây..."></textarea>
                <div class="btn-group mt-sm">
                  <button class="btn btn-teal btn-sm" onclick="checkLocalProduction('mspi_${esc(pid)}', 'mspf_${esc(pid)}', ${JSON.stringify(pr.sample_en).replaceAll('"', "&quot;")}, ${JSON.stringify(pr.keywords || []).replaceAll('"', "&quot;")}, '${esc(pid)}')">✓ Kiểm tra nhanh &amp; Xem mẫu</button>
                  <button class="btn btn-mint btn-sm" onclick="checkProductionWithAI('${esc(pid)}', 'mspi_${esc(pid)}', 'mspf_${esc(pid)}', ${JSON.stringify(pr.prompt_vi).replaceAll('"', "&quot;")}, ${JSON.stringify(pr.source_en || "").replaceAll('"', "&quot;")}, ${JSON.stringify(pr.sample_en).replaceAll('"', "&quot;")}, ${JSON.stringify(active.title).replaceAll('"', "&quot;")})">🤖 Gia sư AI chấm bài này</button>
                </div>
                <div id="mspf_${esc(pid)}"></div>
              </div>
            `;
          }).join("")}
        </div>
      </div>
    </div>
  `;
}

function selectMicroLesson(id) {
  state.activeMicroId = id;
  renderMicroskillsTrack();
}

function checkMicroQuiz(lessonId, idx, picked) {
  const ls = (state.curriculum?.microskills_lessons || []).find((x) => x.id === lessonId);
  if (!ls) return;
  const q = ls.quiz[idx];
  const ok = picked === q.answer;
  const card = document.getElementById(`msq_${lessonId}_${idx}`);
  if (card) { card.classList.toggle("ok", ok); card.classList.toggle("wrong", !ok); }
  const fb = document.getElementById(`msqf_${lessonId}_${idx}`);
  if (fb) fb.innerHTML = `<div class="drill-feedback ${ok ? "ok" : "wrong"}">${ok ? "✅ Chuẩn chiến thuật!" : `❌ Đáp án đúng: <strong>${esc(q.answer)}</strong>`}<br/>💡 ${esc(q.explanation_vi)}</div>`;
}

// ---- 2C. Foundation Drills Track (Error Fix / Collocation / Translate / Dictation) ----

function renderDrillsTrack() {
  const cur = state.curriculum;
  const doneSet = new Set(cur.done_ids || []);
  const sub = state.drillsSub;

  let body = "";
  if (sub === "error_fix") {
    body = (cur.error_fix || []).map((it, idx) => `
      <div class="question-card ${doneSet.has(it.id) ? "ok" : ""}">
        <div style="display:flex;justify-content:space-between;margin-bottom:6px;">
          <span class="status-pill coral">#${idx + 1} · ${esc(it.category)}</span>
          ${doneSet.has(it.id) ? `<span class="status-pill mint">✓ Đã xong</span>` : ""}
        </div>
        <div style="font-size:15.5px;font-weight:700;color:var(--amber);margin-bottom:6px;">"${esc(it.sentence)}"</div>
        <div class="muted" style="margin-bottom:8px;">${esc(it.question)}</div>
        ${it.options.map((opt) => `
          <label class="option-label">
            <input type="radio" name="ef_${esc(it.id)}" value="${esc(opt)}" onchange="checkErrorFix('${esc(it.id)}', this.value)" />
            <span>${esc(opt)}</span>
          </label>
        `).join("")}
        <div id="eff_${esc(it.id)}"></div>
      </div>
    `).join("");
  } else if (sub === "collocations") {
    body = (cur.collocations || []).map((it, idx) => `
      <div class="question-card ${doneSet.has(it.id) ? "ok" : ""}">
        <div style="display:flex;justify-content:space-between;margin-bottom:6px;">
          <span class="status-pill mint">Collocation #${idx + 1}</span>
          ${doneSet.has(it.id) ? `<span class="status-pill mint">✓ Đã thuộc</span>` : ""}
        </div>
        <div class="q-title">${esc(it.sentence)}</div>
        <div class="btn-group">
          ${it.options.map((opt) => `<button class="btn btn-sm btn-ghost" onclick="checkCollocation('${esc(it.id)}', ${JSON.stringify(opt).replaceAll('"', "&quot;")})">${esc(opt)}</button>`).join("")}
        </div>
        <div id="colf_${esc(it.id)}"></div>
      </div>
    `).join("");
  } else if (sub === "translate") {
    body = (cur.translate || []).map((it, idx) => `
      <div class="question-card ${doneSet.has(it.id) ? "ok" : ""}">
        <div style="display:flex;justify-content:space-between;margin-bottom:6px;">
          <span class="status-pill amber">Câu ${idx + 1} · Mức Band ${esc(it.level)}</span>
          ${doneSet.has(it.id) ? `<span class="status-pill mint">✓ Đạt chuẩn</span>` : ""}
        </div>
        <div class="q-title">🇻🇳 ${esc(it.vi)}</div>
        <div class="muted" style="margin-bottom:8px;">💡 Từ khóa gợi ý: <code style="color:var(--mint);">${esc(it.hint)}</code></div>
        <textarea id="tri_${esc(it.id)}" rows="2" placeholder="Nhập câu dịch tiếng Anh của bạn..."></textarea>
        <div class="btn-group mt-sm">
          <button class="btn btn-mint btn-sm" onclick="checkTranslateAI('${esc(it.id)}')">🤖 Gia sư AI sửa câu này</button>
          <button class="btn btn-teal btn-sm" onclick="revealTranslate('${esc(it.id)}')">👁️ Xem câu mẫu</button>
          <button class="btn btn-ghost btn-sm" onclick="sendSentenceToReview(${JSON.stringify(it.sample).replaceAll('"', "&quot;")}, ${JSON.stringify(it.vi).replaceAll('"', "&quot;")}, 'Dịch câu')">+ Ôn tập</button>
        </div>
        <div id="trf_${esc(it.id)}"></div>
      </div>
    `).join("");
  } else {
    body = (cur.dictation || []).map((it, idx) => `
      <div class="question-card ${doneSet.has(it.id) ? "ok" : ""}">
        <div style="display:flex;justify-content:space-between;margin-bottom:8px;">
          <span class="status-pill mint">Dictation #${idx + 1} · ${esc(it.topic)}</span>
          ${doneSet.has(it.id) ? `<span class="status-pill mint">✓ Nghe chuẩn</span>` : ""}
        </div>
        <div class="btn-group" style="margin-bottom:8px;">
          <button class="btn btn-mint btn-sm" onclick="speakWithBrowser(${JSON.stringify(it.text).replaceAll('"', "&quot;")}, 0.80)">🐢 Nghe chậm (0.8x)</button>
          <button class="btn btn-teal btn-sm" onclick="speakWithBrowser(${JSON.stringify(it.text).replaceAll('"', "&quot;")}, 1.0)">🔊 Nghe chuẩn</button>
          <button class="btn btn-ghost btn-sm" onclick="stopBrowserSpeech()">⏹ Dừng</button>
        </div>
        <input type="text" id="dici_${esc(it.id)}" placeholder="Gõ lại câu tiếng Anh bạn nghe được..." />
        <div class="btn-group mt-sm">
          <button class="btn btn-mint btn-sm" onclick="checkInlineDictation('dici_${esc(it.id)}', 'dicf_${esc(it.id)}', ${JSON.stringify(it.text).replaceAll('"', "&quot;")}, ${JSON.stringify(it.vi).replaceAll('"', "&quot;")}, '${esc(it.id)}')">✓ Kiểm tra từng chữ</button>
          <button class="btn btn-ghost btn-sm" onclick="revealInlineDictation('dicf_${esc(it.id)}', ${JSON.stringify(it.text).replaceAll('"', "&quot;")}, ${JSON.stringify(it.vi).replaceAll('"', "&quot;")})">👁️ Xem đáp án</button>
        </div>
        <div id="dicf_${esc(it.id)}"></div>
      </div>
    `).join("");
  }

  document.getElementById("roadmap-content").innerHTML = `
    <div class="card">
      <div class="pill-tabs" style="margin-bottom:16px;">
        <button class="pill-tab ${sub === "error_fix" ? "active" : ""}" onclick="setDrillsSub('error_fix')">🔧 Sửa lỗi sai kinh điển (20)</button>
        <button class="pill-tab ${sub === "collocations" ? "active" : ""}" onclick="setDrillsSub('collocations')">🧩 Collocation 5.0–6.0 (20)</button>
        <button class="pill-tab ${sub === "translate" ? "active" : ""}" onclick="setDrillsSub('translate')">✍️ Dịch Việt → Anh (15)</button>
        <button class="pill-tab ${sub === "dictation" ? "active" : ""}" onclick="setDrillsSub('dictation')">🎧 Nghe chép chính tả (15)</button>
      </div>
      ${body}
    </div>
  `;
}

function setDrillsSub(sub) { state.drillsSub = sub; renderDrillsTrack(); }

async function markFoundationItem(id) {
  try {
    const res = await api("/api/foundation/complete", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ item_id: id, done: true }),
    });
    if (state.curriculum) state.curriculum.done_ids = res.done_ids;
  } catch (_) {}
}

function checkErrorFix(id, picked) {
  const it = (state.curriculum?.error_fix || []).find((x) => x.id === id);
  if (!it) return;
  const ok = picked === it.correct;
  document.getElementById(`eff_${id}`).innerHTML = `<div class="drill-feedback ${ok ? "ok" : "wrong"}">${ok ? "✅ Chính xác!" : `❌ Đáp án: <strong>${esc(it.correct)}</strong>`}<br/>💡 ${esc(it.explanation_vi)}</div>`;
  if (ok) markFoundationItem(id);
}

function checkCollocation(id, picked) {
  const it = (state.curriculum?.collocations || []).find((x) => x.id === id);
  if (!it) return;
  const ok = picked === it.correct;
  document.getElementById(`colf_${id}`).innerHTML = `<div class="drill-feedback ${ok ? "ok" : "wrong"}">${ok ? "✅ Chuẩn Collocation!" : `❌ Đáp án: <strong>${esc(it.correct)}</strong>`}<br/>💡 ${esc(it.meaning_vi)}</div>`;
  if (ok) markFoundationItem(id);
}

function revealTranslate(id) {
  const it = (state.curriculum?.translate || []).find((x) => x.id === id);
  if (it) document.getElementById(`trf_${id}`).innerHTML = `<div class="drill-feedback ok">🌟 <strong>Câu mẫu Band ${esc(it.level)}:</strong> ${esc(it.sample)}</div>`;
}

async function checkTranslateAI(id) {
  const it = (state.curriculum?.translate || []).find((x) => x.id === id);
  const userEn = (document.getElementById(`tri_${id}`)?.value || "").trim();
  if (!it || !userEn) { showToast("Hãy gõ câu dịch tiếng Anh trước nhé!"); return; }
  try {
    showLoading("🤖 Gia sư AI đang chấm & sửa câu dịch...");
    const res = await api("/api/foundation/check-translate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ item_id: id, vi_text: it.vi, user_en: userEn, sample_en: it.sample }),
    });
    hideLoading();
    if (res.done_ids && state.curriculum) state.curriculum.done_ids = res.done_ids;
    document.getElementById(`trf_${id}`).innerHTML = `
      <div class="drill-feedback ${res.is_good ? "ok" : "wrong"}">
        <strong>Điểm: ${Number(res.score_10).toFixed(1)}/10</strong> — ${esc(res.feedback_vi)}<br/>
        ✏️ <strong>Sửa từ câu bạn:</strong> ${esc(res.corrected)}<br/>
        🌟 <strong>Diễn đạt tự nhiên (5.5–6.0):</strong> ${esc(res.natural_55)}<br/>
        📌 <em>Mẹo: ${esc(res.grammar_tip_vi)}</em>
      </div>
    `;
  } catch (err) {
    hideLoading();
    showToast(err.message);
  }
}

function _normWords(s) {
  return String(s || "").toLowerCase().replace(/[^a-z0-9'\s-]/g, " ").trim().split(/\s+/).filter(Boolean);
}

function checkInlineDictation(inputId, fbId, target, vi, markId = null) {
  const raw = document.getElementById(inputId)?.value || "";
  const tWords = _normWords(target);
  const uWords = _normWords(raw);
  let okCnt = 0;
  const htmlWords = tWords.map((w, i) => {
    const ok = uWords[i] === w || uWords.includes(w);
    if (ok) okCnt++;
    return `<span class="${ok ? "word-ok" : "word-miss"}">${esc(w)}</span>`;
  }).join(" ");
  const pct = Math.round((okCnt / Math.max(1, tWords.length)) * 100);
  document.getElementById(fbId).innerHTML = `
    <div class="drill-feedback ${pct >= 85 ? "ok" : "wrong"}">
      <strong>Độ chính xác: ${pct}% (${okCnt}/${tWords.length} từ)</strong>
      <div style="margin:6px 0;font-size:14.5px;">${htmlWords}</div>
      <div class="muted">🇻🇳 ${esc(vi)}</div>
    </div>
  `;
  if (pct >= 85 && markId) markFoundationItem(markId);
}

function revealInlineDictation(fbId, target, vi) {
  document.getElementById(fbId).innerHTML = `<div class="drill-feedback ok"><strong>Đáp án:</strong> ${esc(target)}<br/><span class="muted">🇻🇳 ${esc(vi)}</span></div>`;
}

// ------------------------------------------------------------------ 3. ÔN TẬP (SRS HUB)

async function loadReviewHub() {
  try {
    const data = await api("/api/vocab");
    state.reviewItems = data.items || [];
    const due = state.reviewItems.filter((x) => x.is_due ?? !x.mastered).length;
    document.getElementById("nav-review-count").textContent = due;
    document.getElementById("review-subtitle").textContent = `${state.reviewItems.length} thẻ tổng cộng · ${due} thẻ đến hạn ôn hôm nay (lịch ôn: 1 → 3 → 7 → 14 → 30 ngày).`;
    renderReviewList();
  } catch (err) {
    showToast(err.message);
  }
}

function renderReviewList() {
  const q = (document.getElementById("review-search")?.value || "").trim().toLowerCase();
  const filtered = state.reviewItems.filter((it) => {
    const isDue = it.is_due ?? !it.mastered;
    if (state.reviewFilter === "due" && !isDue) return false;
    if (state.reviewFilter === "mastered" && !it.mastered) return false;
    if (q && !it.word.toLowerCase().includes(q) && !(it.meaning_vi || "").toLowerCase().includes(q)) return false;
    return true;
  });
  const el = document.getElementById("review-card-list");
  if (!filtered.length) {
    el.innerHTML = `
      <div style="text-align:center;padding:34px 16px;">
        <h3>${state.reviewFilter === "due" && state.reviewItems.length > 0 ? "🎉 Bạn đã hoàn thành hết thẻ đến hạn hôm nay!" : "Bộ thẻ đang trống"}</h3>
        <p class="muted" style="max-width:480px;margin:8px auto 16px auto;">
          Trong lúc học Ngữ pháp hoặc Từ vựng, hãy bấm <strong>"+ Ôn tập"</strong> để gom thẻ vào đây, hoặc bấm <strong>"+ Tạo thẻ mới"</strong> / <strong>"📋 Dán hàng loạt"</strong> từ Word/Excel.
        </p>
        <button class="btn btn-mint" onclick="openRoadmapTrack('vocab')">Đi tới bộ thẻ Từ vựng →</button>
      </div>
    `;
    return;
  }
  el.innerHTML = filtered.map((v) => {
    const isDue = v.is_due ?? !v.mastered;
    const srsBadge = isDue
      ? `<span class="status-pill coral" style="font-size:11px;padding:2px 8px;">Đến hạn hôm nay</span>`
      : `<span class="status-pill mint" style="font-size:11px;padding:2px 8px;">Ôn lại sau ${v.interval_days || 1} ngày · ${esc(v.next_review_at)}</span>`;
    return `
      <div class="bank-row">
        <div style="flex:1;">
          <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
            <strong style="font-size:15px;color:var(--text);">${esc(v.word)}</strong>
            ${v.ipa ? `<span class="fc-ipa" style="font-size:12.5px;">${esc(v.ipa)}</span>` : ""}
            ${srsBadge}
            ${v.repetitions > 0 ? `<span class="muted" style="font-size:11.5px;">Nhớ liên tiếp: ${v.repetitions} lần</span>` : ""}
            <span class="muted" style="font-size:11.5px;">${esc(v.source_skill)}</span>
          </div>
          <div class="muted" style="margin-top:3px;">${esc(v.meaning_vi)}</div>
        </div>
        <div class="btn-group">
          <button class="btn btn-sm btn-ghost" onclick="speakWithBrowser(${JSON.stringify(v.word).replaceAll('"', "&quot;")}, 0.9)">🔊</button>
          <button class="btn btn-sm btn-teal" onclick="toggleSrsMastered(${v.id}, ${!v.mastered})">${v.mastered ? "↩ Ôn lại" : "✓ Đã thuộc"}</button>
          <button class="btn btn-sm btn-ghost" style="color:var(--coral);" onclick="deleteSrsCard(${v.id})">Xóa</button>
        </div>
      </div>
    `;
  }).join("");
}

document.querySelectorAll("#review-filter-tabs .pill-tab").forEach((b) => {
  b.addEventListener("click", () => {
    state.reviewFilter = b.dataset.rfilter;
    document.querySelectorAll("#review-filter-tabs .pill-tab").forEach((x) => x.classList.toggle("active", x.dataset.rfilter === state.reviewFilter));
    renderReviewList();
  });
});
document.getElementById("review-search").addEventListener("input", renderReviewList);

document.getElementById("btn-start-srs").addEventListener("click", () => {
  const due = state.reviewItems.filter((x) => x.is_due ?? !x.mastered);
  const deck = due.length ? due : state.reviewItems;
  if (!deck.length) { showToast("Chưa có thẻ nào để ôn — hãy bấm + Ôn tập trong Lộ trình hoặc + Tạo thẻ mới!"); return; }
  initFlashcardDeck(deck, "srs");
  document.getElementById("srs-player-mount").classList.remove("hidden");
  rerenderActiveFcHost();
});

function closeSrsPlayer() {
  document.getElementById("srs-player-mount").classList.add("hidden");
  loadReviewHub();
}

async function toggleSrsMastered(id, mastered) {
  await api(`/api/vocab/${id}`, { method: "PATCH", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ mastered }) });
  loadReviewHub();
}

async function deleteSrsCard(id) {
  await api(`/api/vocab/${id}`, { method: "DELETE" });
  loadReviewHub();
}

document.getElementById("btn-open-add-card").addEventListener("click", () => {
  document.getElementById("vocab-modal-title").textContent = "+ Tạo thẻ ôn tập mới";
  document.getElementById("vocab-modal-body").innerHTML = `
    <label>Từ / Cụm từ tiếng Anh:<input type="text" id="mc-word" placeholder="VD: work-life balance" /></label>
    <label>Phiên âm IPA (tùy chọn):<input type="text" id="mc-ipa" placeholder="/ˌwɜːk.laɪf ˈbæl.əns/" /></label>
    <label>Nghĩa tiếng Việt:<input type="text" id="mc-mean" placeholder="cân bằng công việc và cuộc sống" /></label>
    <label>Câu ví dụ tiếng Anh:<input type="text" id="mc-ex" placeholder="Flexible hours improve work-life balance." /></label>
    <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:8px;">
      <button class="btn btn-ghost" onclick="closeModal('vocab-modal')">Hủy</button>
      <button class="btn btn-mint" onclick="submitAddSingleCard()">Lưu thẻ</button>
    </div>
  `;
  openModal("vocab-modal");
});

async function submitAddSingleCard() {
  const word = document.getElementById("mc-word").value.trim();
  if (!word) { showToast("Nhập từ tiếng Anh trước nhé!"); return; }
  const meaning = document.getElementById("mc-mean").value.trim();
  const ex = document.getElementById("mc-ex").value.trim();
  await api("/api/vocab", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      word,
      ipa: document.getElementById("mc-ipa").value.trim(),
      meaning_vi: meaning,
      example: ex,
      examples: ex ? [{ en: ex, cloze: ex.replace(new RegExp(word, "ig"), "•••"), vi: meaning }] : [],
      source_skill: "Tự tạo",
    }),
  });
  closeModal("vocab-modal");
  showToast(`Đã tạo thẻ "${word}"!`);
  loadReviewHub();
}

document.getElementById("btn-open-bulk-card").addEventListener("click", () => {
  document.getElementById("vocab-modal-title").textContent = "📋 Dán danh sách thẻ hàng loạt (Word / Excel / Docs)";
  document.getElementById("vocab-modal-body").innerHTML = `
    <p class="muted">Mỗi dòng 1 thẻ theo dạng: <code>từ tiếng Anh | nghĩa tiếng Việt | câu ví dụ</code> (hoặc copy thẳng 2–3 cột từ Excel/Google Sheets).</p>
    <textarea id="mc-bulk" rows="8" placeholder="raise awareness | nâng cao nhận thức | Schools should raise awareness of recycling.&#10;conduct research | tiến hành nghiên cứu | Scientists conduct research every year."></textarea>
    <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:8px;">
      <button class="btn btn-ghost" onclick="closeModal('vocab-modal')">Hủy</button>
      <button class="btn btn-mint" onclick="submitBulkCards()">Nhập toàn bộ</button>
    </div>
  `;
  openModal("vocab-modal");
});

async function submitBulkCards() {
  const raw_text = document.getElementById("mc-bulk").value;
  if (!raw_text.trim()) return;
  const res = await api("/api/vocab/bulk", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ raw_text }) });
  closeModal("vocab-modal");
  showToast(`Đã nhập thành công ${res.added} thẻ vào bộ Ôn tập!`);
  loadReviewHub();
}

// ------------------------------------------------------------------ 4. KHO ĐỀ (188 EXERCISES + EXAM ROOMS)

async function loadBank() {
  try {
    const data = await api("/api/bank");
    state.bankItems = data.items || [];
    state.bankStats = data.stats || { total: 0, by_skill: {} };
    document.getElementById("nav-bank-count").textContent = state.bankStats.total;
    const bankHead = document.getElementById("bank-total-heading");
    if (bankHead) bankHead.textContent = state.bankStats.total;

    const placementCount = state.bankStats.by_skill?.placement?.total ?? state.bankItems.filter(item => item.skill === "placement").length;
    document.getElementById("bank-breakdown").textContent =
      `${state.bankStats.total - placementCount} bài luyện theo kỹ năng và ${placementCount} bài kiểm tra đầu vào.`;

    const tiles = [
      ["listening", "🎧 Listening", "mint"],
      ["reading", "📖 Reading", "coral"],
      ["writing", "✍️ Writing", "amber"],
      ["speaking", "🎙️ Speaking", "mint"],
    ];
    document.getElementById("bank-skill-tiles").innerHTML = tiles.map(([sk, label, acc]) => {
      const info = state.bankStats.by_skill?.[sk] || { total: 0, unserved: 0 };
      return `
        <div class="question-card clickable" style="margin:0;" onclick="setBankFilter('${sk}')">
          <div class="eyebrow ${acc}">${label}</div>
          <div style="font-size:24px;font-weight:800;color:var(--mint);">${info.total} đề</div>
          <div class="muted">${info.unserved} đề mới chưa mở</div>
        </div>
      `;
    }).join("");
    renderBankList();
  } catch (err) {
    showToast(err.message);
  }
}

function setBankFilter(sk) {
  state.bankFilter = sk;
  document.querySelectorAll("#bank-filter-pills .pill-tab").forEach((b) => b.classList.toggle("active", b.dataset.bskill === sk));
  renderBankList();
}

function setBankLevelFilter(lvl) {
  state.bankLevelFilter = lvl;
  document.querySelectorAll("#bank-level-bar .pill-tab").forEach((b) => b.classList.toggle("active", b.dataset.blevel === lvl));
  renderBankList();
}

function showNewPractice() {
  document.getElementById("bank-search").value = "";
  setBankLevelFilter("all");
  setBankFilter("all");
  document.getElementById("bank-search").value = "bài mới";
  renderBankList();
  document.getElementById("bank-items-list").scrollIntoView();
}

function renderBankList() {
  const q = (document.getElementById("bank-search")?.value || "").trim().toLowerCase();
  const list = state.bankItems.filter((it) => {
    if (state.bankFilter !== "all" && it.skill !== state.bankFilter) return false;
    if (state.bankLevelFilter !== "all" && (it.level || "") !== state.bankLevelFilter) return false;
    if (q === "bài mới") return it.new_formats;
    if (q && !it.title.toLowerCase().includes(q) && !(it.subtype || "").toLowerCase().includes(q) && !(it.topic || "").toLowerCase().includes(q)) return false;
    return true;
  });
  const icons = { listening: "🎧", reading: "📖", writing: "✍️", speaking: "🎙️", placement: "🎯" };
  document.getElementById("bank-items-list").innerHTML = list.length
    ? list.map((it) => {
        const lvlBadge = it.level
          ? `<span class="status-pill ${it.level === "Level 3" ? "coral" : (it.level === "Level 2" ? "amber" : "mint")}" style="font-size:11px;padding:2px 8px;margin-left:6px;">${esc(it.level)}${it.level === "Level 3" ? " · Chuẩn thi" : ""}</span>`
          : "";
        const metrics = [
          it.word_count ? `~${it.word_count} từ` : "",
          it.question_count ? `${it.question_count} câu` : "",
        ].filter(Boolean).join(" · ");
        return `
          <div class="bank-row">
            <div>
              <div style="font-weight:700;color:var(--text);display:flex;align-items:center;flex-wrap:wrap;gap:4px;">
                <span>${icons[it.skill] || "📝"} ${esc(it.title)}</span>${lvlBadge}
              </div>
              <div class="muted" style="margin-top:2px;">
                ${esc(it.skill.toUpperCase())}${it.subtype ? " · " + esc(it.subtype) : ""}${metrics ? " · " + esc(metrics) : ""} ·
                ${it.source === "ai" ? "✨ AI soạn" : "📦 Có sẵn"} ·
                ${it.times_served > 0 ? `Đã mở ${it.times_served} lần` : "Mới"}
              </div>
            </div>
            <button class="btn btn-teal btn-sm" onclick="openExamFromBank(${it.id}, '${esc(it.skill)}')">Mở làm ngay →</button>
          </div>
        `;
      }).join("")
    : `<p class="muted">Không tìm thấy đề phù hợp với bộ lọc hiện tại.</p>`;
}

document.querySelectorAll("#bank-filter-pills .pill-tab").forEach((b) => b.addEventListener("click", () => setBankFilter(b.dataset.bskill)));
document.querySelectorAll("#bank-level-bar .pill-tab").forEach((b) => b.addEventListener("click", () => setBankLevelFilter(b.dataset.blevel)));
document.getElementById("bank-search").addEventListener("input", renderBankList);
document.getElementById("btn-bank-add-modal").addEventListener("click", () => openModal("bank-ai-modal"));
document.getElementById("btn-confirm-bank-ai").addEventListener("click", async () => {
  const [skill, subtype] = document.getElementById("bank-ai-skill").value.split("|");
  const topic = document.getElementById("bank-ai-topic").value.trim();
  try {
    closeModal("bank-ai-modal");
    showLoading("✨ AI đang soạn thêm 1 đề mới vào kho...");
    await api("/api/bank/generate", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ skill, subtype, topic }) });
    hideLoading();
    document.getElementById("bank-ai-topic").value = "";
    showToast("Đã thêm đề mới vào Kho!");
    loadBank();
  } catch (err) {
    hideLoading();
    showToast(err.message);
  }
});

function showBankBrowser() {
  document.getElementById("bank-browser-panel").classList.remove("hidden");
  document.getElementById("exam-room-panel").classList.add("hidden");
}

async function openExamFromBank(bankId, skill) {
  try {
    const data = await api(`/api/bank/${bankId}`);
    if (skill === "writing") {
      state.writingData = {
        taskType: data.task_type || (data.bank_subtype?.includes("1") ? "Task 1" : "Task 2"),
        title: data.title || "",
        prompt: data.prompt || "",
        tips: data.outline_tips_vi || [],
        vocab: data.useful_vocab || [],
        bankSource: data.bank_source,
      };
      openAiTool(state.writingData.taskType === "Task 1" ? "writing1" : "writing2");
      return;
    }
    if (skill === "speaking") {
      if (state.lastUserAudioUrl) URL.revokeObjectURL(state.lastUserAudioUrl);
      state.lastUserAudioBlob = state.lastUserAudioUrl = null;
      state.speakingData = data;
      openAiTool("speaking");
      return;
    }
    if (skill === "placement") {
      state.placementData = data;
      state.placementStep = 1;
      state.placementAnswers = { listening: {}, reading: {}, writing: "", speaking: "" };
      openAiTool("placement");
      return;
    }

    document.getElementById("bank-browser-panel").classList.add("hidden");
    const room = document.getElementById("exam-room-panel");
    room.classList.remove("hidden");
    if (skill === "listening") renderListeningRoom(data);
    if (skill === "reading") renderReadingRoom(data);
  } catch (err) {
    showToast(err.message);
  }
}

function exerciseDiagram(ex) {
  return ex.diagram ? `<pre class="exercise-diagram">${esc(ex.diagram)}</pre>` : "";
}

function listeningReview(ex, index) {
  const turn = ex.questions[index]?.replay_turn;
  if (!Number.isInteger(turn)) return "";
  const start = Math.max(0, turn - 1);
  const lines = ex.dialogue.slice(start, turn + 1);
  return `<details><summary>Nghe lại và xem lời thoại</summary>
    ${lines.map(line => `<p>${esc(line.speaker)} — ${esc(line.text)}</p>`).join("")}
    <button class="btn btn-ghost" onclick="speakDialogueWithBrowser(state.activeListening.dialogue.slice(${start}, ${turn + 1}))">Nghe đoạn này bằng giọng máy</button></details>`;
}

function renderListeningRoom(ex) {
  state.activeListening = ex;
  const room = document.getElementById("exam-room-panel");
  const audioHtml = ex.audio_url
    ? `<audio id="ls-audio" controls src="${esc(ex.audio_url)}"></audio>
       <button class="btn btn-sm btn-ghost" onclick="setAudioSpeed('ls-audio', 0.85)">0.85x</button>
       <button class="btn btn-sm btn-ghost" onclick="setAudioSpeed('ls-audio', 1.0)">1.0x</button>
       <button class="btn btn-sm btn-ghost" onclick="setAudioSpeed('ls-audio', 1.15)">1.15x</button>`
    : `${ex.audio_pending ? `<span class="status-pill mint"><span class="mini-spinner"></span> Đang thu giọng bản xứ...</span>` : ""}
       <button class="btn btn-mint btn-sm" onclick="speakDialogueWithBrowser(state.activeListening.dialogue)">🔊 Nghe ngay bằng giọng máy</button>
       <button class="btn btn-ghost btn-sm" onclick="stopBrowserSpeech()">⏹ Dừng</button>`;

  room.innerHTML = `
    <div class="card">
      <div class="card-head">
        <div>
          <button class="btn btn-sm btn-ghost" onclick="showBankBrowser()" style="margin-bottom:8px;">← Quay lại Kho đề</button>
          <h2>🎧 ${esc(ex.title)}</h2>
          <p class="muted">${esc(ex.part)} · ${esc(ex.context_vi)}</p>
        </div>
        <span class="status-pill ${ex.level === "Level 3" ? "coral" : "mint"}">${esc(ex.level_label || `${ex.questions.length} câu · ${ex.part}`)}</span>
      </div>
      ${exerciseDiagram(ex)}
      <div class="audio-bar" id="ls-audio-bar">${audioHtml}</div>
      ${ex.questions.map((q, i) => `
        <div class="question-card">
          <div class="q-title">Câu ${i + 1} (${esc(q.qtype)}): ${esc(q.question)}</div>
          ${q.options?.length
            ? q.options.map((opt) => `<label class="option-label"><input type="${q.qtype === 'Multiple Answer' ? 'checkbox' : 'radio'}" name="lsq_${esc(q.id)}" value="${esc(opt)}" /><span>${esc(opt)}</span></label>`).join("")
            : `<input type="text" id="lst_${esc(q.id)}" placeholder="Điền tối đa 2 từ / số..." />`}
        </div>
      `).join("")}
      <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-top:14px;">
        <details>
          <summary class="muted clickable">👀 Xem Transcript (mở sau khi làm xong)</summary>
          <div class="passage-box mt-sm" style="max-height:220px;">${(ex.dialogue || []).map((t,index) => `<button class="btn btn-sm btn-ghost" onclick="speakDialogueWithBrowser([state.activeListening.dialogue[${index}]])">Nghe và nói theo</button> <strong>${esc(t.speaker)}:</strong> ${esc(t.text)}`).join("\n\n")}</div>
        </details>
        <button class="btn btn-mint btn-lg" onclick="submitListeningRoom()">🏆 Nộp bài &amp; Xem giải thích</button>
      </div>
    </div>
    <div id="ls-room-result" class="mt-md"></div>
  `;

  if (ex.audio_pending && ex.bank_id) {
    startAudioPoll("listening", ex.bank_id, (st) => {
      if (state.activeListening?.bank_id !== ex.bank_id) return;
      if (st.audio_url) {
        state.activeListening.audio_url = st.audio_url;
        const bar = document.getElementById("ls-audio-bar");
        if (bar) {
          bar.innerHTML = `<audio id="ls-audio" controls src="${esc(st.audio_url)}"></audio>
            <button class="btn btn-sm btn-ghost" onclick="setAudioSpeed('ls-audio', 0.85)">0.85x</button>
            <button class="btn btn-sm btn-ghost" onclick="setAudioSpeed('ls-audio', 1.0)">1.0x</button>
            <button class="btn btn-sm btn-ghost" onclick="setAudioSpeed('ls-audio', 1.15)">1.15x</button>`;
        }
        showToast("🔊 Audio giọng bản xứ đã sẵn sàng!");
      }
    });
  }
}

async function submitListeningRoom() {
  const ex = state.activeListening;
  const answers = {};
  ex.questions.forEach((q) => {
    if (q.options?.length) answers[q.id] = Array.from(document.querySelectorAll(`input[name="lsq_${q.id}"]:checked`), input => input.value).join(" | ");
    else answers[q.id] = (document.getElementById(`lst_${q.id}`)?.value || "").trim();
  });
  const res = await api("/api/listening/grade", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ exercise: ex, answers }) });
  document.getElementById("ls-room-result").innerHTML = `
    <div class="card">
      <div class="card-head">
        <h3>Kết quả Listening: ${res.correct_count}/${res.total} câu đúng</h3>
        <span class="status-pill mint">Band ước tính ${Number(res.band_score).toFixed(1)}</span>
      </div>
      <p class="muted">${esc(res.summary_vi)}</p>
      ${res.details.map((d, i) => `
        <div class="question-card ${d.is_correct ? "ok" : "wrong"}">
          <div class="q-title">Câu ${i + 1}: ${d.is_correct ? "✅ Đúng" : "❌ Sai"}</div>
          <div>Bạn chọn: <strong>${esc(d.user_answer)}</strong> · Đáp án: <strong style="color:var(--mint);">${esc(d.correct_answer)}</strong></div>
          <div class="muted mt-xs">💡 ${esc(d.explanation_vi)}</div>
          ${listeningReview(ex, i)}
        </div>
      `).join("")}
      ${renderSuggestedVocabStrip(res.key_vocab, "Listening")}
    </div>
  `;
  showToast(`Đã lưu Listening Band ước tính ${Number(res.band_score).toFixed(1)}!`);
}

function renderReadingRoom(ex) {
  state.activeReading = ex;
  document.getElementById("exam-room-panel").innerHTML = `
    <div class="card">
      <div class="card-head">
        <div>
          <button class="btn btn-sm btn-ghost" onclick="showBankBrowser()" style="margin-bottom:8px;">← Quay lại Kho đề</button>
          <h2>📖 ${esc(ex.title)}</h2>
        </div>
        <span class="status-pill ${ex.level === "Level 3" ? "coral" : (ex.level === "Level 2" ? "amber" : "mint")}">${esc(ex.level_label || `${ex.questions.length} câu chuẩn IELTS`)}</span>
      </div>
      <div class="grid-2">
        <div class="passage-box">${esc(ex.passage)}${exerciseDiagram(ex)}</div>
        <div>
          ${ex.questions.map((q, i) => `
            <div class="question-card">
              <div class="q-title">Câu ${i + 1} (${esc(q.qtype)}): ${esc(q.question)}</div>
              ${q.options?.length
                ? q.options.map((opt) => `<label class="option-label"><input type="radio" name="rdq_${esc(q.id)}" value="${esc(opt)}" /><span>${esc(opt)}</span></label>`).join("")
                : `<input type="text" id="rdt_${esc(q.id)}" placeholder="Điền 1–2 từ từ bài đọc..." />`}
            </div>
          `).join("")}
          <div style="text-align:right;margin-top:12px;">
            <button class="btn btn-mint btn-lg" onclick="submitReadingRoom()">🏆 Nộp bài &amp; Xem dẫn chứng</button>
          </div>
        </div>
      </div>
    </div>
    <div id="rd-room-result" class="mt-md"></div>
  `;
}

async function submitReadingRoom() {
  const ex = state.activeReading;
  const answers = {};
  ex.questions.forEach((q) => {
    if (q.options?.length) answers[q.id] = document.querySelector(`input[name="rdq_${q.id}"]:checked`)?.value || "";
    else answers[q.id] = (document.getElementById(`rdt_${q.id}`)?.value || "").trim();
  });
  const res = await api("/api/reading/grade", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ exercise: ex, answers }) });
  document.getElementById("rd-room-result").innerHTML = `
    <div class="card">
      <div class="card-head">
        <h3>Kết quả Reading: ${res.correct_count}/${res.total} câu đúng</h3>
        <span class="status-pill mint">Band ước tính ${Number(res.band_score).toFixed(1)}</span>
      </div>
      ${res.details.map((d, i) => `
        <div class="question-card ${d.is_correct ? "ok" : "wrong"}">
          <div class="q-title">Câu ${i + 1}: ${d.is_correct ? "✅ Đúng" : "❌ Sai"}</div>
          <div>Bạn chọn: <strong>${esc(d.user_answer)}</strong> · Đáp án: <strong style="color:var(--mint);">${esc(d.correct_answer)}</strong></div>
          ${d.evidence_quote ? `<div style="color:var(--amber);font-style:italic;margin-top:4px;">📌 Dẫn chứng: "${esc(d.evidence_quote)}"</div>` : ""}
          <div class="muted mt-xs">💡 ${esc(d.explanation_vi)}</div>
        </div>
      `).join("")}
      ${renderSuggestedVocabStrip(res.key_vocab, "Reading")}
    </div>
  `;
  showToast(`Đã lưu Reading Band ước tính ${Number(res.band_score).toFixed(1)}!`);
}

function renderSuggestedVocabStrip(list, skill) {
  if (!list?.length) return "";
  return `
    <div class="mt-md">
      <div class="eyebrow mint">TỪ VỰNG ĂN ĐIỂM TỪ BÀI NÀY (Bấm "+ Ôn tập" để lưu vào bộ thẻ)</div>
      <div class="grid-2 mt-xs">
        ${list.map((v) => `
          <div class="bank-row" style="margin:0;">
            <div>
              <strong style="color:var(--text);">${esc(v.word)}</strong> <span class="fc-ipa" style="font-size:12px;">${esc(v.ipa || "")}</span>
              <div class="muted">${esc(v.meaning_vi)}</div>
            </div>
            <button class="btn btn-sm btn-teal" onclick="saveVocabObj(${JSON.stringify(v).replaceAll('"', "&quot;")}, '${esc(skill)}')">+ Ôn tập</button>
          </div>
        `).join("")}
      </div>
    </div>
  `;
}

async function saveVocabObj(v, skill) {
  await api("/api/vocab", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      word: v.word,
      ipa: v.ipa || "",
      meaning_vi: v.meaning_vi || "",
      example: v.example || "",
      band_level: v.band_level || "5.5",
      source_skill: skill,
      examples: v.example ? [{ en: v.example, cloze: v.example.replace(new RegExp(v.word, "ig"), "•••"), vi: v.meaning_vi || "" }] : [],
    }),
  });
  showToast(`Đã lưu "${v.word}" vào bộ Ôn tập!`);
}

// ------------------------------------------------------------------ 5. CÔNG CỤ AI

document.querySelectorAll("#tools-switcher .pill-tab").forEach((b) => {
  b.addEventListener("click", () => {
    state.activeTool = b.dataset.tool;
    renderActiveTool();
  });
});

function renderActiveTool() {
  document.querySelectorAll("#tools-switcher .pill-tab").forEach((b) => b.classList.toggle("active", b.dataset.tool === state.activeTool));
  const t = state.activeTool;
  if (t === "writing2" || t === "writing1") renderWritingTool(t === "writing1" ? "Task 1" : "Task 2");
  else if (t === "speaking") renderSpeakingTool();
  else if (t === "placement") renderPlacementTool();
  else if (t === "tutor") renderTutorTool();
  else renderHistoryTool();
}

function _parseNumCell(s) {
  const cleaned = String(s || "").replace(/,/g, "").match(/-?\d+(?:\.\d+)?/);
  return cleaned ? parseFloat(cleaned[0]) : null;
}

function _buildTask1SvgChart(headers, bodyRows) {
  if (!headers || headers.length < 2 || !bodyRows || !bodyRows.length) return "";
  const valCols = headers.slice(1);
  const series = bodyRows.map((row) => ({
    label: row[0] || "",
    values: valCols.map((_, ci) => _parseNumCell(row[ci + 1])),
  })).filter((s) => s.values.some((v) => v !== null));
  if (!series.length) return "";

  const allVals = series.flatMap((s) => s.values.filter((v) => v !== null));
  const maxV = Math.max(...allVals, 1);
  const niceMax = Math.ceil((maxV * 1.12) / (maxV > 50 ? 10 : (maxV > 10 ? 5 : 1))) * (maxV > 50 ? 10 : (maxV > 10 ? 5 : 1));
  const palette = ["#162D4E", "#C53B32", "#D4891A", "#177245", "#2B6CB0", "#7C3AED"];
  const isTimeSeries = valCols.length >= 2 && valCols.every((h) => /\b(19|20)\d{2}\b/.test(h) || /^(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|q[1-4])/i.test(h));

  const W = 560, H = 220, padL = 44, padR = 20, padT = 18, padB = 34;
  const plotW = W - padL - padR;
  const plotH = H - padT - padB;
  const yOf = (v) => padT + plotH - (v / niceMax) * plotH;

  const gridLines = [0, 0.25, 0.5, 0.75, 1].map((frac) => {
    const val = Math.round(niceMax * frac * 10) / 10;
    const y = yOf(val).toFixed(1);
    return `<line x1="${padL}" y1="${y}" x2="${W - padR}" y2="${y}" stroke="#E4DED2" stroke-width="1"/>
            <text x="${padL - 6}" y="${(Number(y) + 4).toFixed(1)}" text-anchor="end" fill="#647387" font-size="10.5">${val}</text>`;
  }).join("");

  let chartShapes = "";
  let legendItems = [];

  if (isTimeSeries) {
    const xStep = valCols.length > 1 ? plotW / (valCols.length - 1) : 0;
    const xLabels = valCols.map((h, i) => {
      const x = (padL + i * xStep).toFixed(1);
      return `<text x="${x}" y="${H - 10}" text-anchor="middle" fill="#162D4E" font-size="11" font-weight="700">${esc(h)}</text>`;
    }).join("");

    const lines = series.map((s, si) => {
      const color = palette[si % palette.length];
      legendItems.push({ label: s.label, color });
      const pts = s.values.map((v, ci) => v === null ? null : { x: padL + ci * xStep, y: yOf(v), v }).filter(Boolean);
      const poly = pts.map((p) => `${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(" ");
      const dots = pts.map((p) => `
        <circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="4" fill="${color}" stroke="#FFFFFF" stroke-width="1.5">
          <title>${esc(s.label)}: ${p.v}</title>
        </circle>
        <text x="${p.x.toFixed(1)}" y="${(p.y - 7).toFixed(1)}" text-anchor="middle" fill="${color}" font-size="9.5" font-weight="700">${p.v}</text>
      `).join("");
      return `<polyline fill="none" stroke="${color}" stroke-width="2.6" stroke-linejoin="round" points="${poly}"/>${dots}`;
    }).join("");
    chartShapes = xLabels + lines;
  } else {
    const groupW = plotW / series.length;
    const barGap = 4;
    const innerW = Math.max(20, groupW * 0.72);
    const barW = Math.max(8, Math.min(34, (innerW - barGap * (valCols.length - 1)) / valCols.length));
    valCols.forEach((h, ci) => legendItems.push({ label: h, color: palette[ci % palette.length] }));

    chartShapes = series.map((s, si) => {
      const cx = padL + si * groupW + groupW / 2;
      const totalBarsW = valCols.length * barW + (valCols.length - 1) * barGap;
      const startX = cx - totalBarsW / 2;
      const bars = s.values.map((v, ci) => {
        if (v === null) return "";
        const color = palette[ci % palette.length];
        const x = startX + ci * (barW + barGap);
        const y = yOf(v);
        const bh = Math.max(2, padT + plotH - y);
        return `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${barW.toFixed(1)}" height="${bh.toFixed(1)}" rx="3" fill="${color}">
                  <title>${esc(s.label)} — ${esc(valCols[ci])}: ${v}</title>
                </rect>
                <text x="${(x + barW / 2).toFixed(1)}" y="${(y - 4).toFixed(1)}" text-anchor="middle" fill="${color}" font-size="9.5" font-weight="700">${v}</text>`;
      }).join("");
      const shortLbl = s.label.length > 16 ? s.label.slice(0, 15) + "…" : s.label;
      return `${bars}<text x="${cx.toFixed(1)}" y="${H - 10}" text-anchor="middle" fill="#162D4E" font-size="10.5" font-weight="700">${esc(shortLbl)}</text>`;
    }).join("");
  }

  const legendHtml = legendItems.map((it) =>
    `<span style="display:inline-flex;align-items:center;gap:5px;font-size:12px;color:var(--text-soft);"><span style="width:10px;height:10px;border-radius:3px;background:${it.color};display:inline-block;"></span>${esc(it.label)}</span>`
  ).join("");

  return `
    <div style="margin-bottom:12px;background:#FFFFFF;border:1px solid var(--border);border-radius:10px;padding:12px;">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:8px;">
        <div class="eyebrow coral" style="margin:0;">📈 BIỂU ĐỒ TRỰC QUAN (${isTimeSeries ? "BIỂU ĐỒ ĐƯỜNG" : "BIỂU ĐỒ CỘT SO SÁNH"})</div>
        <div style="display:flex;flex-wrap:wrap;gap:10px;">${legendHtml}</div>
      </div>
      <svg viewBox="0 0 ${W} ${H}" style="width:100%;max-height:240px;display:block;">
        ${gridLines}
        <line x1="${padL}" y1="${padT + plotH}" x2="${W - padR}" y2="${padT + plotH}" stroke="#94A3B8" stroke-width="1.2"/>
        ${chartShapes}
      </svg>
    </div>
  `;
}

function _mapCellClass(cellText) {
  const s = String(cellText || "").toLowerCase();
  if (/(car park|bus|road|lane|path|street|station|bridge)/.test(s)) return "map-road";
  if (/\b(park|woods?|farmland|garden|forest|trees?|green)\b/.test(s)) return "map-green";
  if (/\b(pier|river|lake|harbour|harbor|water|sea)\b/.test(s)) return "map-water";
  return "";
}

function renderProcessPreview(promptText) {
  const arrowLine = String(promptText || "")
    .split(/\r?\n/)
    .map((l) => l.trim())
    .find((l) => (l.match(/→/g) || []).length >= 3);
  if (!arrowLine) return "";
  const steps = arrowLine.split("→").map((s) => s.trim()).filter(Boolean);
  if (steps.length < 4) return "";
  return `
    <div class="data-table-wrap">
      <div class="map-compass-row">
        <div class="eyebrow mint" style="margin:0;">Sơ đồ quy trình trong đề</div>
        <span class="map-compass-pill">${steps.length} bước liên tiếp</span>
      </div>
      <div class="process-flow">
        ${steps.map((step, i) => `
          <div class="process-step">
            <span class="process-num">${String(i + 1).padStart(2, "0")}</span>
            <span>${esc(step)}${i < steps.length - 1 ? " →" : ""}</span>
          </div>
        `).join("")}
      </div>
    </div>
  `;
}

function renderMarkdownTablePreview(promptText) {
  const tablesHtml = String(promptText || "").split(/\r?\n\s*\r?\n/).map(block => {
    const table = renderSingleTable(block);
    if (!table) return "";
    return `<div style="overflow:auto"><strong>${esc(block.split("|")[0].trim())}</strong>${table}</div>`;
  }).join("");
  if (tablesHtml) return tablesHtml;
  return renderProcessPreview(promptText);
}

function renderSingleTable(promptText) {
  const lines = String(promptText || "").split(/\r?\n/);
  const tableLines = [];
  for (let i = 0; i < lines.length; i++) {
    const ln = lines[i].trim();
    if (ln.startsWith("|") && ln.endsWith("|") && ln.split("|").length >= 3) {
      tableLines.push(ln);
    } else if (tableLines.length >= 2) {
      break;
    } else {
      tableLines.length = 0;
    }
  }
  if (tableLines.length < 2) return "";
  const parseRow = (r) => r.replace(/^\||\|$/g, "").split("|").map((c) => c.trim());
  const headers = parseRow(tableLines[0]);
  const isSep = (r) => /^[\s|:-]+$/.test(r);
  const bodyRows = tableLines.slice(1).filter((r) => !isSep(r)).map(parseRow);
  if (!bodyRows.length) return "";
  const isMap = headers.includes("West");
  const svgChart = isMap ? "" : _buildTask1SvgChart(headers, bodyRows);
  return `
    <div class="data-table-wrap">
      ${svgChart}
      <div class="map-compass-row">
        <div class="eyebrow mint" style="margin:0;">${isMap ? "Sơ đồ khu vực theo hướng" : "Thông tin trong đề"}</div>
        ${isMap ? `<span class="map-compass-pill">↑ North ở phía trên</span>` : ""}
      </div>
      <table class="academic-table">
        <thead><tr>${headers.map((h) => `<th>${esc(h)}</th>`).join("")}</tr></thead>
        <tbody>${bodyRows.map((row) => `<tr>${row.map((c) => `<td class="${isMap ? _mapCellClass(c) : ""}">${esc(c)}</td>`).join("")}</tr>`).join("")}</tbody>
      </table>
    </div>
  `;
}

const writingDrafts = {};

function renderWritingTool(taskType) {
  const minW = taskType === "Task 1" ? 150 : 250;
  const mins = taskType === "Task 1" ? 20 : 40;
  if (state.writingData.taskType !== taskType) {
    state.writingData = writingDrafts[taskType] || {taskType, title:"", prompt:"", essay:""};
  }
  writingDrafts[taskType] = state.writingData;
  state.writingSec = mins * 60;
  clearInterval(state.writingTimer);
  state.writingTimer = null;

  const rubric = [
    [taskType === "Task 1" ? "Task Achievement" : "Task Response", "25%", taskType === "Task 1" ? "Nêu tổng quan, chọn đặc điểm chính và so sánh dựa trên dữ liệu của đề." : "Trả lời đủ các vế của đề, phát triển quan điểm bằng lý do và ví dụ."],
    ["Coherence & Cohesion", "25%", "Tổ chức đoạn theo ý chính, liên kết câu tự nhiên."],
    ["Lexical Resource", "25%", "Dùng đúng Collocation và paraphrase từ đề bài."],
    ["Grammatical Range & Accuracy", "25%", "Kết hợp câu đơn/ghép/phức, tránh lỗi Comma Splice."],
  ];

  document.getElementById("tools-stage").innerHTML = `
    <div class="writing-layout">
      <div style="display:flex;flex-direction:column;gap:16px;">
        <div class="card">
          <div class="card-head">
            <div>
              <div class="eyebrow mint">CHẤM IELTS WRITING · ${esc(taskType.toUpperCase())}</div>
              <h2 id="wt-title">${esc(state.writingData.title || `IELTS Writing ${taskType}`)}</h2>
            </div>
            <div class="btn-group">
              <button class="btn btn-teal btn-sm" onclick="loadWritingPrompt('${taskType}', 'bank')">⚡ Lấy đề từ Kho</button>
              <button class="btn btn-ghost btn-sm" onclick="loadWritingPrompt('${taskType}', 'ai')">✨ AI soạn đề mới</button>
            </div>
          </div>
          <div id="wt-table-preview">${taskType === "Task 1" ? renderMarkdownTablePreview(state.writingData.prompt || "") : ""}</div>
          <label>Đề bài (dán nguyên văn đề hoặc bấm "Lấy đề từ Kho"):
            <textarea id="wt-prompt" rows="5" placeholder="Dán đề bài Writing ${taskType} vào đây..." oninput="state.writingData.prompt=this.value;${taskType === "Task 1" ? "document.getElementById('wt-table-preview').innerHTML=renderMarkdownTablePreview(this.value);" : ""}">${esc(state.writingData.prompt || "")}</textarea>
          </label>
          ${writingExample(state.writingData.title)}
          ${state.writingData.tips?.length ? `
            <div class="card-amber mt-sm" style="font-size:13px;">
              <strong>💡 Gợi ý dàn ý:</strong>
              <ul style="margin:6px 0;padding-left:18px;">${state.writingData.tips.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>
              ${state.writingData.vocab?.length ? `<div><strong>Từ gợi ý:</strong> ${state.writingData.vocab.map((v) => `<span class="status-pill" style="margin:2px;font-size:11.5px;">${esc(v)}</span>`).join("")}</div>` : ""}
            </div>` : ""}
          ${taskType === "Task 1" ? `
            <div class="mt-sm">
              <label class="muted">Tải ảnh biểu đồ / bảng số liệu (tùy chọn):
                <input type="file" id="wt-chart" accept="image/*" />
              </label>
            </div>` : ""}
        </div>

        <div class="card">
          <div class="card-head">
            <h3>✍️ Bài viết của bạn</h3>
            <div class="btn-group">
              <span class="status-pill" id="wt-wc">0 từ, tối thiểu ${minW}</span>
              <span class="timer-pill" id="wt-timer">${mins}:00</span>
              <button class="btn btn-sm btn-ghost" id="wt-timer-btn" onclick="toggleWritingTimer(${mins})">▶ Bấm giờ</button>
            </div>
          </div>
          <textarea id="wt-essay" rows="15" placeholder="Viết bài IELTS ${taskType} của bạn tại đây..." oninput="state.writingData.essay=this.value;updateWritingWordCount(${minW})">${esc(state.writingData.essay || "")}</textarea>
          <div style="display:flex;justify-content:flex-end;margin-top:12px;">
            <button class="btn btn-mint btn-lg" onclick="submitWritingGrade('${taskType}')">🏆 Chấm bài theo 4 tiêu chí IELTS</button>
          </div>
        </div>

        <div id="wt-result"></div>
      </div>

      <aside class="card" style="position:sticky;top:86px;">
        <div class="eyebrow amber">THANG CHẤM CHUẨN IELTS</div>
        <h3 style="margin-bottom:12px;">4 Tiêu chí chấm điểm</h3>
        ${rubric.map(([name, pct, desc]) => `
          <div class="rubric-item">
            <div class="rubric-top"><span>${name}</span><span style="color:var(--mint);">${pct}</span></div>
            <div class="muted" style="font-size:12.5px;">${desc}</div>
          </div>
        `).join("")}
        <div class="card-amber mt-sm" style="font-size:12.5px;">
          🎯 <strong>Mẹo đạt 5.5+:</strong> Đủ tối thiểu ${minW} từ, chia 4 đoạn rõ, không dính lỗi Comma Splice và nhớ xem lại bài mẫu nâng cấp sau khi chấm!
        </div>
      </aside>
    </div>
  `;
  updateWritingWordCount(minW);
}

function updateWritingWordCount(minW) {
  const txt = document.getElementById("wt-essay")?.value || "";
  const w = (txt.trim().match(/\b\w+(?:'\w+)?\b/g) || []).length;
  const el = document.getElementById("wt-wc");
  if (el) {
    el.textContent = `${w} từ, tối thiểu ${minW}`;
    el.className = `status-pill ${w >= minW ? "mint" : "amber"}`;
  }
}

function toggleWritingTimer(mins) {
  const btn = document.getElementById("wt-timer-btn");
  if (state.writingTimer) {
    clearInterval(state.writingTimer);
    state.writingTimer = null;
    btn.textContent = "▶ Tiếp tục";
    return;
  }
  btn.textContent = "⏸ Dừng";
  state.writingTimer = setInterval(() => {
    state.writingSec = Math.max(0, state.writingSec - 1);
    const m = String(Math.floor(state.writingSec / 60)).padStart(2, "0");
    const s = String(state.writingSec % 60).padStart(2, "0");
    const el = document.getElementById("wt-timer");
    if (el) el.textContent = `${m}:${s}`;
    if (state.writingSec === 0) { clearInterval(state.writingTimer); state.writingTimer = null; showToast("⏰ Hết giờ Writing!"); }
  }, 1000);
}

async function loadWritingPrompt(taskType, mode) {
  try {
    if (mode === "ai") showLoading(`✨ Đang soạn đề Writing ${taskType} mới...`);
    const data = await api("/api/writing/generate", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ task_type: taskType, mode }) });
    hideLoading();
    state.writingData = { taskType, title: data.title, prompt: data.prompt, tips: data.outline_tips_vi || [], vocab: data.useful_vocab || [], bankSource: data.bank_source };
    renderWritingTool(taskType);
    showToast("Đã nạp đề Writing!");
  } catch (err) {
    hideLoading();
    showToast(err.message);
  }
}

async function submitWritingGrade(taskType) {
  const prompt_text = (document.getElementById("wt-prompt")?.value || "").trim();
  const essay = (document.getElementById("wt-essay")?.value || "").trim();
  if (!prompt_text || !essay) { showToast("Nhập đầy đủ đề bài và bài viết trước khi chấm nhé!"); return; }
  const form = new FormData();
  form.append("task_type", taskType);
  form.append("title", state.writingData.title || `IELTS Writing ${taskType}`);
  form.append("prompt_text", prompt_text);
  form.append("essay", essay);
  const chart = document.getElementById("wt-chart")?.files?.[0];
  if (chart) form.append("chart_image", chart);
  try {
    showLoading("🏆 Giám khảo AI đang chấm 4 tiêu chí & sửa từng câu...");
    const res = await api("/api/writing/grade", { method: "POST", body: form });
    hideLoading();
    const c = res.criteria, cm = res.criteria_comments_vi;
    const rows = [
      ["Task Response", c.task_response, cm.task_response],
      ["Coherence & Cohesion", c.coherence_cohesion, cm.coherence_cohesion],
      ["Lexical Resource", c.lexical_resource, cm.lexical_resource],
      ["Grammatical Range", c.grammatical_range, cm.grammatical_range],
    ];
    document.getElementById("wt-result").innerHTML = `
      <div class="card" style="border-color:var(--mint);">
        <div class="card-head">
          <div><h3>🏆 Kết quả chấm Writing (${res.word_count} từ)</h3><span class="muted">Đã tự động lưu vào tiến độ &amp; biểu đồ Band</span></div>
          <span class="status-pill mint" style="font-size:17px;padding:7px 16px;">Band ${Number(res.overall_band).toFixed(1)}</span>
        </div>
        <div class="grid-2">
          ${rows.map(([n, sc, note]) => `
            <div class="rubric-item">
              <div class="rubric-top"><span>${n}</span><span style="color:var(--mint);">${Number(sc).toFixed(1)}</span></div>
              <div class="bar-track" style="margin:6px 0;"><div class="bar-fill" style="width:${(sc / 9) * 100}%"></div></div>
              <div class="muted">${esc(note)}</div>
            </div>
          `).join("")}
        </div>
        <div class="mt-md">
          <h4>🔧 Sửa lỗi từng câu</h4>
          ${(res.corrections || []).map((x) => `
            <div class="card-coral mt-xs">
              <div class="err-old">${esc(x.original)}</div>
              <div class="err-new">→ ${esc(x.corrected)}</div>
              <div class="muted">${esc(x.explanation_vi)}</div>
            </div>
          `).join("")}
        </div>
        <div class="mt-md">
          <h4>🌟 Bài viết nâng cấp mẫu (${esc(res.upgraded_target_label || "Tham khảo")})</h4>
          <div class="passage-box mt-xs">${esc(res.upgraded_essay)}</div>
        </div>
        ${renderSuggestedVocabStrip(res.vocab_suggestions, "Writing")}
      </div>
    `;
    showToast(`Đã lưu điểm Writing Band ${Number(res.overall_band).toFixed(1)}!`);
  } catch (err) {
    hideLoading();
    showToast(err.message);
  }
}

// ---- Speaking AI Tool ----

function renderSpeakingTool() {
  const sp = state.speakingData;
  const stage = document.getElementById("tools-stage");
  stage.innerHTML = `
    <div class="card">
      <div class="card-head">
        <div>
          <div class="eyebrow coral">SPEAKING EXAMINER · MIC + SHADOWING AUDIO</div>
          <h2>Phòng luyện Speaking cùng Giám khảo AI</h2>
        </div>
        <div class="btn-group">
          <select id="sp-part-sel" style="width:auto;margin:0;">
            <option value="Part 1" ${sp?.part === "Part 1" ? "selected" : ""}>Part 1 — Phỏng vấn ngắn</option>
            <option value="Part 2" ${sp?.part === "Part 2" ? "selected" : ""}>Part 2 — Cue Card (1p + 2p)</option>
            <option value="Part 3" ${sp?.part === "Part 3" ? "selected" : ""}>Part 3 — Thảo luận</option>
          </select>
          <button class="btn btn-mint btn-sm" onclick="fetchSpeakingTool('bank')">⚡ Lấy đề từ Kho</button>
          <button class="btn btn-ghost btn-sm" onclick="fetchSpeakingTool('ai')">✨ AI soạn đề mới</button>
        </div>
      </div>
      <div id="sp-active-body">
        ${sp ? buildSpeakingBodyHtml(sp) : `<p class="muted" style="padding:20px 0;">Bấm <strong>⚡ Lấy đề từ Kho</strong> (84 bộ đề sẵn) để mở ngay câu hỏi Speaking.</p>`}
      </div>
    </div>
    <div id="sp-tool-result" class="mt-md"></div>
  `;
  if (sp?.audio_pending && sp?.bank_id) {
    startAudioPoll("speaking", sp.bank_id, (st) => {
      if (state.speakingData?.bank_id !== sp.bank_id) return;
      if (st.audio_url) {
        state.speakingData.audio_url = st.audio_url;
        const bar = document.getElementById("sp-examiner-audio");
        if (bar) bar.innerHTML = `<span>🔊 Giám khảo hỏi:</span><audio controls src="${esc(st.audio_url)}"></audio>`;
        showToast("🔊 Giọng Giám khảo đã sẵn sàng!");
      }
    });
  }
}

function buildSpeakingBodyHtml(sp) {
  const aud = sp.audio_url
    ? `<span>🔊 Giám khảo hỏi:</span><audio controls src="${esc(sp.audio_url)}"></audio>`
    : `${sp.audio_pending ? `<span class="status-pill mint"><span class="mini-spinner"></span> Đang thu giọng giám khảo...</span>` : ""}
       <button class="btn btn-teal btn-sm" onclick="speakWithBrowser(state.speakingData.examiner_intro + ' ' + state.speakingData.questions.join(' '))">🔊 Nghe ngay bằng giọng máy</button>`;
  return `
    <div class="audio-bar" id="sp-examiner-audio">${aud}</div>
    <div class="card-teal" style="padding:20px;">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;">
        <h3>${esc(sp.part)} — ${esc(sp.topic)}</h3>
        <div class="btn-group">
          ${sp.prep_seconds > 0 ? `<button class="btn btn-sm btn-ghost" onclick="startSpTimer(${sp.prep_seconds}, 'Chuẩn bị')">⏱ Chuẩn bị (${sp.prep_seconds}s)</button>` : ""}
          <button class="btn btn-sm btn-ghost" onclick="startSpTimer(${sp.speak_seconds || 90}, 'Nói')">⏱ Bấm giờ nói (${sp.speak_seconds || 90}s)</button>
          <span class="timer-pill" id="sp-timer">00:00</span>
        </div>
      </div>
      <ol style="margin:10px 0 0 0;padding-left:20px;color:#fff;font-weight:600;">
        ${(sp.questions || []).map((q) => `<li style="margin:6px 0;">${esc(q)}</li>`).join("")}
      </ol>
      ${sp.cue_card_bullets?.length ? `<div class="mt-sm"><strong>You should say:</strong><ul>${sp.cue_card_bullets.map((b) => `<li>${esc(b)}</li>`).join("")}</ul></div>` : ""}
    </div>
    <div class="card-amber mt-sm" style="font-size:13px;">
      <strong>💡 Mẹo &amp; Cụm từ mở rộng:</strong> ${(sp.tips_vi || []).join(" · ")}
      <div class="mt-xs">${(sp.useful_phrases || []).map((p) => `<span class="status-pill" style="margin:2px;font-size:11.5px;">${esc(p)}</span>`).join("")}</div>
    </div>
    <div class="recorder-box mt-md">
      <span class="rec-dot" id="sp-rec-dot"></span>
      <button class="btn btn-coral" id="sp-rec-btn" onclick="toggleMicRec('sp-answer-box', 'sp-rec-btn', 'sp-rec-dot')">🎙️ Bắt đầu ghi âm trả lời</button>
      <span class="muted">Ghi âm qua micro (tự nhận diện lời nói &amp; lưu file nghe lại giọng bạn) hoặc gõ trực tiếp bên dưới.</span>
    </div>
    <div id="sp-user-audio-slot">
      ${state.lastUserAudioUrl ? `<div class="self-audio-box"><strong>🎧 Giọng ghi âm của bạn:</strong><audio controls src="${esc(state.lastUserAudioUrl)}"></audio></div>` : ""}
    </div>
    <textarea id="sp-answer-box" rows="5" class="mt-sm" placeholder="Lời nói của bạn sẽ tự chuyển thành chữ ở đây..."></textarea>
    <div style="display:flex;justify-content:flex-end;margin-top:12px;">
      <button class="btn btn-mint btn-lg" onclick="submitSpeakingTool()">🏆 Chấm Speaking &amp; Nghe mẫu Shadowing</button>
    </div>
  `;
}

async function fetchSpeakingTool(mode) {
  const part = document.getElementById("sp-part-sel")?.value || "Part 1";
  try {
    if (mode === "ai") showLoading(`🎙️ Đang soạn đề Speaking ${part}...`);
    const data = await api("/api/speaking/generate", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ part, mode }) });
    hideLoading();
    state.speakingData = data;
    state.lastUserAudioBlob = null;
    if (state.lastUserAudioUrl) { try { URL.revokeObjectURL(state.lastUserAudioUrl); } catch (_) {} state.lastUserAudioUrl = null; }
    renderSpeakingTool();
  } catch (err) {
    hideLoading();
    showToast(err.message);
  }
}

function startSpTimer(sec, label) {
  clearInterval(state.speakingTimer);
  let left = sec;
  const tick = () => {
    const el = document.getElementById("sp-timer");
    if (el) el.textContent = `${String(Math.floor(left / 60)).padStart(2, "0")}:${String(left % 60).padStart(2, "0")}`;
    if (left <= 0) { clearInterval(state.speakingTimer); showToast(`⏰ Hết giờ ${label}!`); }
    left--;
  };
  tick();
  state.speakingTimer = setInterval(tick, 1000);
}

async function toggleMicRec(boxId, btnId, dotId) {
  const btn = document.getElementById(btnId);
  const dot = document.getElementById(dotId);
  if (state.mediaRecorder?.state === "recording") {
    state.mediaRecorder.stop();
    btn.textContent = "🎙️ Ghi âm lại";
    dot.classList.remove("live");
    return;
  }
  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    state.audioChunks = [];
    state.recordingTarget = boxId;
    const mr = new MediaRecorder(stream);
    state.mediaRecorder = mr;
    mr.ondataavailable = (e) => { if (e.data.size > 0) state.audioChunks.push(e.data); };
    mr.onstop = async () => {
      stream.getTracks().forEach((t) => t.stop());
      const mime = mr.mimeType || "audio/webm";
      const blob = new Blob(state.audioChunks, { type: mime });
      if (state.lastUserAudioUrl) {
        try { URL.revokeObjectURL(state.lastUserAudioUrl); } catch (_) {}
      }
      state.lastUserAudioUrl = URL.createObjectURL(blob);
      const userAudioSlot = document.getElementById("sp-user-audio-slot");
      if (userAudioSlot && state.recordingTarget === "sp-answer-box") {
        userAudioSlot.innerHTML = `<div class="self-audio-box"><strong>🎧 Nghe lại giọng ghi âm của bạn:</strong><audio controls src="${esc(state.lastUserAudioUrl)}"></audio></div>`;
      }
      let filename = "speaking.webm";
      if (mime.includes("mp4") || mime.includes("m4a") || mime.includes("aac")) filename = "speaking.m4a";
      else if (mime.includes("ogg")) filename = "speaking.ogg";
      else if (mime.includes("wav")) filename = "speaking.wav";
      state.lastUserAudioBlob = blob;
      state.lastUserAudioFilename = filename;
      const fd = new FormData();
      fd.append("audio", blob, filename);
      try {
        showLoading("🎙️ Đang nhận diện giọng nói...");
        const res = await api("/api/transcribe", { method: "POST", body: fd });
        hideLoading();
        const box = document.getElementById(state.recordingTarget);
        if (box) box.value = box.value.trim() ? `${box.value.trim()}\n${res.transcript}` : res.transcript;
        showToast("Đã chuyển giọng nói thành văn bản!");
      } catch (err) {
        hideLoading();
        showToast(err.message);
      }
    };
    mr.start();
    btn.textContent = "⏹ Dừng ghi âm";
    dot.classList.add("live");
  } catch (_) {
    showToast("Không mở được micro trình duyệt — bạn có thể cấp quyền mic hoặc gõ trực tiếp.");
  }
}

async function submitSpeakingTool() {
  const sp = state.speakingData;
  const transcript = (document.getElementById("sp-answer-box")?.value || "").trim();
  const hasBlob = !!state.lastUserAudioBlob;
  if (!sp || (!transcript && !hasBlob)) { showToast("Hãy ghi âm hoặc nhập câu trả lời trước nhé!"); return; }
  const promptSummary = [sp.examiner_intro, ...(sp.questions || []), ...(sp.cue_card_bullets || [])].filter(Boolean).join("\n");
  try {
    let res;
    if (hasBlob) {
      showLoading("🎙️ Giám khảo AI đang NGHE trực tiếp bản ghi âm của bạn để chấm phát âm & tạo mẫu Shadowing...");
      const fd = new FormData();
      fd.append("part", sp.part);
      fd.append("topic", sp.topic || "");
      fd.append("prompt_summary", promptSummary);
      fd.append("transcript", transcript);
      fd.append("audio", state.lastUserAudioBlob, state.lastUserAudioFilename || "speaking.webm");
      res = await api("/api/speaking/grade-audio", { method: "POST", body: fd });
    } else {
      showLoading("🏆 Giám khảo đang chấm Speaking & thu âm mẫu Shadowing...");
      res = await api("/api/speaking/grade", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ part: sp.part, topic: sp.topic, prompt_summary: promptSummary, transcript }),
      });
    }
    hideLoading();
    const c = res.criteria, cm = res.criteria_comments_vi;
    const rows = [
      ["Fluency & Coherence", c.fluency_coherence, cm.fluency_coherence],
      ["Lexical Resource", c.lexical_resource, cm.lexical_resource],
      ["Grammatical Range", c.grammatical_range, cm.grammatical_range],
      ...(res.graded_from_audio ? [["Pronunciation", c.pronunciation_naturalness, cm.pronunciation_naturalness]] : []),
    ];
    document.getElementById("sp-tool-result").innerHTML = `
      <div class="card" style="border-color:var(--mint);">
        <div class="card-head">
          <h3>${res.graded_from_audio ? "Kết quả bài nói" : "Ước lượng từ bản chép lời"} · ${esc(sp.part)}</h3>
          <span class="status-pill mint" style="font-size:17px;padding:7px 16px;">Band ${Number(res.overall_band).toFixed(1)}</span>
        </div>
        <div class="grid-2">
          ${rows.map(([n, sc, note]) => `
            <div class="rubric-item">
              <div class="rubric-top"><span>${n}</span><span style="color:var(--mint);">${Number(sc).toFixed(1)}</span></div>
              <div class="bar-track" style="margin:6px 0;"><div class="bar-fill" style="width:${(sc / 9) * 100}%"></div></div>
              <div class="muted">${esc(note)}</div>
            </div>
          `).join("")}
        </div>
        ${res.pronunciation_note_vi ? `<div class="${res.graded_from_audio ? "self-audio-box" : "honesty-note"}">${esc(res.pronunciation_note_vi)}</div>` : ""}
        ${state.lastUserAudioUrl ? `<div class="self-audio-box"><strong>🎧 Nghe lại bản ghi âm của bạn để tự đối chiếu:</strong><audio controls src="${esc(state.lastUserAudioUrl)}"></audio></div>` : ""}
        <div class="mt-md">
          <h4>🌟 Mẫu trả lời nâng cấp · ${esc(res.upgraded_target_label || "Luyện Shadowing")}</h4>
          ${res.upgraded_audio_url ? `<div class="audio-bar mt-xs"><audio controls src="${esc(res.upgraded_audio_url)}"></audio></div>` : `<button class="btn btn-sm btn-teal mt-xs" onclick="speakWithBrowser(${JSON.stringify(res.upgraded_answer).replaceAll('"', "&quot;")})">🔊 Nghe mẫu</button>`}
          <div class="passage-box mt-xs">${esc(res.upgraded_answer)}</div>
        </div>
        ${renderSuggestedVocabStrip(res.vocab_suggestions, "Speaking")}
      </div>
    `;
    showToast(`Đã lưu điểm Speaking Band ${Number(res.overall_band).toFixed(1)}!`);
  } catch (err) {
    hideLoading();
    showToast(err.message);
  }
}

// ---- Placement Tool ----

function renderPlacementTool() {
  const pl = state.placementData;
  document.getElementById("tools-stage").innerHTML = `
    <div class="card">
      <div class="card-head">
        <div>
          <div class="eyebrow amber">DIAGNOSTIC TEST · 4 KỸ NĂNG</div>
          <h2>Kiểm tra nhanh 4 kỹ năng</h2><p>Điểm chỉ giúp chọn bài học ban đầu. Bài ngắn và bản chép lời nói có giới hạn khi ước lượng band và phát âm.</p><button class="btn btn-teal" onclick="openPracticeExam()">Kiểm tra chuyên sâu có đồng hồ</button>
        </div>
        <div class="btn-group">
          <button class="btn btn-mint btn-sm" onclick="fetchPlacementTool('bank')">⚡ Mở bài có sẵn</button>
          <button class="btn btn-ghost btn-sm" onclick="fetchPlacementTool('ai')">✨ AI soạn bài mới</button>
        </div>
      </div>
      ${pl ? buildPlacementWizardHtml(pl) : `<p class="muted" style="padding:18px 0;">Bấm <strong>⚡ Mở bài có sẵn</strong> để làm bài kiểm tra 4 kỹ năng (Listening có audio thật, Reading, Writing, Speaking) và cập nhật điểm Band tổng.</p>`}
    </div>
    <div id="pl-tool-result" class="mt-md"></div>
  `;
}

async function fetchPlacementTool(mode) {
  try {
    if (mode === "ai") showLoading("🎯 Đang soạn bài Test 4 kỹ năng mới...");
    const data = await api("/api/placement/generate", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ mode }) });
    hideLoading();
    state.placementData = data;
    state.placementStep = 1;
    state.placementAnswers = { listening: {}, reading: {}, writing: "", speaking: "" };
    renderPlacementTool();
  } catch (err) {
    hideLoading();
    showToast(err.message);
  }
}

function savePlStepInputs() {
  const pl = state.placementData;
  if (!pl) return;
  if (state.placementStep === 1) pl.listening.questions.forEach((q) => { const c = document.querySelector(`input[name="pll_${q.id}"]:checked`); if (c) state.placementAnswers.listening[q.id] = c.value; });
  if (state.placementStep === 2) pl.reading.questions.forEach((q) => { const c = document.querySelector(`input[name="plr_${q.id}"]:checked`); if (c) state.placementAnswers.reading[q.id] = c.value; });
  if (state.placementStep === 3) { const e = document.getElementById("plw-box"); if (e) state.placementAnswers.writing = e.value; }
  if (state.placementStep === 4) { const e = document.getElementById("pls-box"); if (e) state.placementAnswers.speaking = e.value; }
}

function goPlStep(n) { savePlStepInputs(); state.placementStep = n; renderPlacementTool(); }

function buildPlacementWizardHtml(pl) {
  const s = state.placementStep;
  const nav = `<div class="pill-tabs" style="margin-bottom:16px;">
    ${[1, 2, 3, 4].map((n, i) => `<button class="pill-tab ${s === n ? "active" : ""}" onclick="goPlStep(${n})">${n}. ${["Listening", "Reading", "Writing", "Speaking"][i]}</button>`).join("")}
  </div>`;
  if (s === 1) {
    const l = pl.listening;
    return `${nav}<h3>Phần 1 — ${esc(l.title)}</h3><p class="muted">${esc(l.context_vi)}</p>
      <div class="audio-bar">${l.audio_url ? `<audio controls src="${esc(l.audio_url)}"></audio>` : `<button class="btn btn-mint btn-sm" onclick="speakDialogueWithBrowser(state.placementData.listening.dialogue)">🔊 Nghe bằng giọng máy</button>`}</div>
      ${l.questions.map((q, i) => `<div class="question-card"><div class="q-title">Câu ${i + 1}: ${esc(q.question)}</div>${q.options.map((o) => `<label class="option-label"><input type="radio" name="pll_${esc(q.id)}" value="${esc(o)}" ${state.placementAnswers.listening[q.id] === o ? "checked" : ""}/><span>${esc(o)}</span></label>`).join("")}</div>`).join("")}
      <div style="text-align:right;"><button class="btn btn-mint" onclick="goPlStep(2)">Tiếp: Reading →</button></div>`;
  }
  if (s === 2) {
    const r = pl.reading;
    return `${nav}<h3>Phần 2 — ${esc(r.title)}</h3><div class="grid-2 mt-sm"><div class="passage-box">${esc(r.passage)}</div><div>${r.questions.map((q, i) => `<div class="question-card"><div class="q-title">Câu ${i + 1}: ${esc(q.question)}</div>${q.options.map((o) => `<label class="option-label"><input type="radio" name="plr_${esc(q.id)}" value="${esc(o)}" ${state.placementAnswers.reading[q.id] === o ? "checked" : ""}/><span>${esc(o)}</span></label>`).join("")}</div>`).join("")}</div></div>
      <div style="display:flex;justify-content:space-between;margin-top:12px;"><button class="btn btn-ghost" onclick="goPlStep(1)">← Listening</button><button class="btn btn-mint" onclick="goPlStep(3)">Tiếp: Writing →</button></div>`;
  }
  if (s === 3) {
    return `${nav}<h3>Phần 3 — Writing ngắn</h3><div class="question-card"><div class="q-title">${esc(pl.writing.prompt)}</div><div class="muted">${esc(pl.writing.guidance_vi)}</div></div>
      <textarea id="plw-box" rows="8" placeholder="Viết theo số từ yêu cầu trong đề...">${esc(state.placementAnswers.writing)}</textarea>
      <div style="display:flex;justify-content:space-between;margin-top:12px;"><button class="btn btn-ghost" onclick="goPlStep(2)">← Reading</button><button class="btn btn-mint" onclick="goPlStep(4)">Tiếp: Speaking →</button></div>`;
  }
  return `${nav}<h3>Phần 4 — Speaking: ${esc(pl.speaking.topic)}</h3>
    <div class="question-card"><ol style="margin:0;padding-left:20px;">${pl.speaking.questions.map((q) => `<li>${esc(q)}</li>`).join("")}</ol></div>
    <div class="recorder-box mt-sm"><span class="rec-dot" id="pl-rdot"></span><button class="btn btn-coral btn-sm" id="pl-rbtn" onclick="toggleMicRec('pls-box','pl-rbtn','pl-rdot')">🎙️ Ghi âm</button><span class="muted">Hoặc gõ câu trả lời xuống ô dưới.</span></div>
    <textarea id="pls-box" rows="5" class="mt-sm">${esc(state.placementAnswers.speaking)}</textarea>
    <div style="display:flex;justify-content:space-between;margin-top:14px;"><button class="btn btn-ghost" onclick="goPlStep(3)">← Writing</button><button class="btn btn-mint btn-lg" onclick="submitPlacementTool()">🏆 Nộp bài &amp; Chấm 4 kỹ năng</button></div>`;
}

async function submitPlacementTool() {
  savePlStepInputs();
  try {
    showLoading("🏆 Đang chấm 4 kỹ năng & cập nhật Band trên Dashboard...");
    const data = await api("/api/placement/evaluate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        test_data: state.placementData,
        listening_answers: state.placementAnswers.listening,
        reading_answers: state.placementAnswers.reading,
        writing_answer: state.placementAnswers.writing,
        speaking_transcript: state.placementAnswers.speaking,
      }),
    });
    hideLoading();
    const r = data.report;
    document.getElementById("pl-tool-result").innerHTML = `
      <div class="card-teal">
        <div class="card-head">
          <div><h2>🎓 Kết quả Test 4 Kỹ năng (${esc(r.cefr_level)})</h2><p class="muted" style="color:#d5e2f2;">${esc(r.summary_vi)}</p></div>
          <span class="status-pill mint" style="font-size:18px;padding:8px 18px;">Ước tính ${Number(r.overall_band).toFixed(1)}</span>
        </div>
        <div class="grid-4">
          <div class="rubric-item"><strong>Listening</strong><div style="font-size:20px;color:var(--mint);font-weight:800;">${r.listening_band.toFixed(1)}</div></div>
          <div class="rubric-item"><strong>Reading</strong><div style="font-size:20px;color:var(--mint);font-weight:800;">${r.reading_band.toFixed(1)}</div></div>
          <div class="rubric-item"><strong>Writing</strong><div style="font-size:20px;color:var(--mint);font-weight:800;">${r.writing_band.toFixed(1)}</div></div>
          <div class="rubric-item"><strong>Speaking</strong><div style="font-size:20px;color:var(--mint);font-weight:800;">${r.speaking_band.toFixed(1)}</div></div>
        </div>
      </div>
    `;
    showToast("Đã lưu kết quả Test đầu vào!");
  } catch (err) {
    hideLoading();
    showToast(err.message);
  }
}

// ---- Tutor Chat & History Tools ----

function renderTutorTool() {
  document.getElementById("tools-stage").innerHTML = `
    <div class="card">
      <div class="card-head">
        <div>
          <div class="eyebrow mint">GIA SƯ 1-KÈM-1 · MỤC TIÊU 5.0–5.5+</div>
          <h2>Hỏi đáp trực tiếp với Gia sư IELTS</h2>
        </div>
        <button class="btn btn-sm btn-ghost" onclick="resetTutorChat()">✨ Phiên chat mới</button>
      </div>
      <div class="chat-box" id="tutor-chat-box">
        <div class="chat-bubble assistant"><strong>✦ Gia sư IELTS:</strong> Chào bạn! Cứ hỏi mình bất cứ câu ngữ pháp, cách dùng từ, dàn ý Writing 5.5 hoặc câu trả lời Speaking nào nhé!</div>
      </div>
      <div style="display:flex;gap:10px;margin-top:12px;">
        <input type="text" id="tutor-msg-input" style="margin:0;" placeholder="Nhập câu hỏi cho Gia sư..." onkeydown="if(event.key==='Enter')sendTutorMsg();" />
        <button class="btn btn-mint" onclick="sendTutorMsg()">Gửi ➤</button>
      </div>
    </div>
  `;
}

async function sendTutorMsg() {
  const inp = document.getElementById("tutor-msg-input");
  const msg = (inp?.value || "").trim();
  if (!msg) return;
  inp.value = "";
  const box = document.getElementById("tutor-chat-box");
  box.innerHTML += `<div class="chat-bubble user">${esc(msg)}</div>`;
  const wait = document.createElement("div");
  wait.className = "chat-bubble assistant";
  wait.textContent = "✦ Gia sư đang trả lời...";
  box.appendChild(wait);
  box.scrollTop = box.scrollHeight;
  try {
    const res = await api("/api/tutor/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ message: msg }) });
    wait.innerHTML = `<strong>✦ Gia sư IELTS:</strong>\n${esc(res.reply)}`;
    box.scrollTop = box.scrollHeight;
  } catch (err) {
    wait.innerHTML = `<strong>⚠️ Lỗi:</strong> ${esc(err.message)}`;
  }
}

async function resetTutorChat() {
  renderTutorTool();
  try { await api("/api/tutor/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ message: "Bắt đầu phiên học mới.", reset: true }) }); } catch (_) {}
}

async function renderHistoryTool() {
  const stage = document.getElementById("tools-stage");
  stage.innerHTML = `<div class="card"><div class="card-head"><h3>🗂️ Lịch sử toàn bộ bài đã chấm</h3></div><div id="hist-list-mount">Đang tải...</div></div>`;
  const data = await api("/api/history?limit=60");
  renderRecentCompact(document.getElementById("hist-list-mount"), data.items || []);
}

async function openHistoryDetail(id) {
  const data = await api(`/api/history/${id}`);
  const it = data.item;
  document.getElementById("history-modal-title").textContent = `${it.title} — Band ${Number(it.band_score).toFixed(1)}`;
  document.getElementById("history-modal-body").innerHTML = `
    <div class="muted">${esc(it.skill.toUpperCase())} · ${esc(it.created_at)}</div>
    ${it.user_answer ? `<div class="passage-box" style="max-height:190px;">${esc(it.user_answer)}</div>` : ""}
    <pre style="background:var(--bg);padding:12px;border-radius:12px;overflow:auto;max-height:320px;white-space:pre-wrap;font-size:12.5px;">${esc(JSON.stringify(it.feedback, null, 2))}</pre>
  `;
  openModal("history-modal");
}

// ------------------------------------------------------------------ Zen, Notes, Global Keyboard Shortcuts & Settings

function toggleZenMode(forceOff = false) {
  const on = forceOff ? false : !document.body.classList.contains("zen-mode");
  document.body.classList.toggle("zen-mode", on);
  const btn = document.getElementById("btn-zen-toggle");
  if (btn) {
    btn.classList.toggle("active", on);
    btn.textContent = on ? "✕ Thoát tập trung" : "🧘 Tập trung";
  }
}

document.getElementById("btn-zen-toggle").addEventListener("click", () => toggleZenMode());
document.getElementById("btn-shortcuts-toggle")?.addEventListener("click", () => openModal("shortcuts-modal"));

function _navigateRoadmapItem(delta) {
  const cur = state.curriculum;
  if (!cur || state.view !== "roadmap") return;
  if (state.roadmapTrack === "grammar") {
    const list = learningItems("grammar");
    const idx = list.findIndex((x) => x.id === state.activeGrammarId);
    const next = list[idx + delta];
    if (next) selectGrammarLesson(next.id);
  } else if (state.roadmapTrack === "vocab") {
    const list = learningItems("vocab");
    const idx = list.findIndex((x) => x.id === state.activeVocabTopicId);
    const next = list[idx + delta];
    if (next) selectVocabTopic(next.id);
  } else if (state.roadmapTrack === "pronunciation") {
    const list = cur.pronunciation_lessons || [];
    const idx = list.findIndex((x) => x.id === state.activePronId);
    const next = list[idx + delta];
    if (next) selectPronLesson(next.id);
  } else if (state.roadmapTrack === "microskills") {
    const list = (cur.microskills_lessons || []).filter(item => item.skill !== "foundation");
    const idx = list.findIndex((x) => x.id === state.activeMicroId);
    const next = list[idx + delta];
    if (next) selectMicroLesson(next.id);
  }
}

function _isTypingInField() {
  const el = document.activeElement;
  if (!el) return false;
  const tag = (el.tagName || "").toUpperCase();
  return tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || el.isContentEditable;
}

document.addEventListener("keydown", (e) => {
  const typing = _isTypingInField();

  // 1. Ctrl+Enter inside Writing / Speaking submits immediately
  if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
    if (state.view === "tools" && (state.activeTool === "writing1" || state.activeTool === "writing2")) {
      e.preventDefault();
      submitWritingGrade(state.activeTool === "writing1" ? "Task 1" : "Task 2");
      return;
    }
    if (state.view === "tools" && state.activeTool === "speaking" && state.speakingData) {
      e.preventDefault();
      submitSpeakingTool();
      return;
    }
  }

  // 2. Escape: exit input focus -> close open modal -> close notes drawer -> exit Zen
  if (e.key === "Escape") {
    if (typing) {
      e.preventDefault();
      e.stopPropagation();
      if (typeof document.activeElement?.blur === "function") document.activeElement.blur();
      return;
    }
    const openModals = document.querySelectorAll(".modal:not(.hidden)");
    if (openModals.length) {
      openModals.forEach((m) => m.classList.add("hidden"));
      return;
    }
    const notesDrawer = document.getElementById("notes-drawer");
    if (notesDrawer && !notesDrawer.classList.contains("hidden")) {
      toggleNotesDrawer();
      return;
    }
    if (document.body.classList.contains("zen-mode")) {
      toggleZenMode(true);
    }
    return;
  }

  // 3. Alt + 1..5: jump between the 5 top-level destinations from anywhere
  if (e.altKey && !e.ctrlKey && !e.metaKey) {
    const viewMap = { "1": "home", "2": "roadmap", "3": "review", "4": "bank", "5": "tools" };
    if (viewMap[e.key]) {
      e.preventDefault();
      switchView(viewMap[e.key]);
      return;
    }
  }

  // Never intercept normal typing in inputs/textareas below this point
  if (typing || e.ctrlKey || e.metaKey || e.altKey) return;

  // 4. "?" toggles Keyboard Shortcuts cheatsheet
  if (e.key === "?") {
    e.preventDefault();
    const sm = document.getElementById("shortcuts-modal");
    if (sm) sm.classList.toggle("hidden");
    return;
  }

  // Ignore shortcuts when any modal is open
  if (document.querySelector(".modal:not(.hidden)")) return;

  // 5. Global utilities: Z (Zen), N (Notes), / (Focus Search)
  const low = e.key.toLowerCase();
  if (low === "z") {
    e.preventDefault();
    toggleZenMode();
    return;
  }
  if (low === "n") {
    e.preventDefault();
    toggleNotesDrawer().then(() => {
      const dr = document.getElementById("notes-drawer");
      if (dr && !dr.classList.contains("hidden")) {
        setTimeout(() => document.getElementById("study-notes-textarea")?.focus(), 0);
      }
    });
    return;
  }
  if (e.key === "/") {
    const searchId = state.view === "bank" ? "bank-search" : (state.view === "review" ? "review-search" : null);
    if (searchId) {
      const el = document.getElementById(searchId);
      if (el) {
        e.preventDefault();
        setTimeout(() => { el.focus(); el.select(); }, 0);
        return;
      }
    }
  }

  // 6. Active Recall Flashcard Player shortcuts (Topic Vocab & SM-2 Review)
  if (_isFlashcardPlayerActive()) {
    const card = state.fc.deck[state.fc.index];
    if (e.code === "Space" || e.key === " ") {
      e.preventDefault();
      if (document.activeElement?.tagName === "BUTTON") document.activeElement.blur();
      flipFlashcard();
      return;
    }
    if (e.key === "ArrowRight") { e.preventDefault(); moveFc(1); return; }
    if (e.key === "ArrowLeft") { e.preventDefault(); moveFc(-1); return; }
    if (low === "r" && card) { e.preventDefault(); speakWithBrowser(card.term, 0.9); return; }
    if (low === "f") { e.preventDefault(); toggleFcLang(); return; }
    if (low === "s") { e.preventDefault(); addCurrentCardToSrs(); return; }
    if (low === "t") {
      e.preventDefault();
      if (!state.fc.flipped) {
        state.fc.flipped = true;
        rerenderActiveFcHost(false);
      }
      setTimeout(() => document.getElementById("fc-type-input")?.focus(), 0);
      return;
    }
    if (low === "h" && state.fc.flipped) { e.preventDefault(); giveFcHint(); return; }
    if (low === "v" && state.fc.flipped) { e.preventDefault(); revealFcAnswer(); return; }
    if (e.key === "1" && (state.fc.flipped || state.fc.answered)) { e.preventDefault(); rateFlashcard("need_review"); return; }
    if (e.key === "2" && (state.fc.flipped || state.fc.answered)) { e.preventDefault(); rateFlashcard("remembered"); return; }
  }

  // 7. Roadmap Lesson navigation: [ / ] for prev/next lesson, 1/2/3 for Grammar tabs
  if (state.view === "roadmap") {
    if (e.key === "[") { e.preventDefault(); _navigateRoadmapItem(-1); return; }
    if (e.key === "]") { e.preventDefault(); _navigateRoadmapItem(1); return; }
    if (state.roadmapTrack === "grammar") {
      if (e.key === "1") { e.preventDefault(); setGrammarMode("theory"); return; }
      if (e.key === "2") { e.preventDefault(); setGrammarMode("quiz"); return; }
      if (e.key === "3") { e.preventDefault(); setGrammarMode("production"); return; }
    }
  }

  // 8. Listening Exam Room: Space toggles audio Play/Pause
  if (state.view === "bank" && state.activeListening && !document.getElementById("exam-room-panel")?.classList.contains("hidden")) {
    if (e.code === "Space" || e.key === " ") {
      e.preventDefault();
      const aud = document.getElementById("ls-audio");
      if (aud) {
        if (aud.paused) aud.play();
        else aud.pause();
      } else if ("speechSynthesis" in window && window.speechSynthesis.speaking) {
        stopBrowserSpeech();
      } else {
        speakDialogueWithBrowser(state.activeListening.dialogue);
      }
    }
  }
}, true);

async function toggleNotesDrawer() {
  const dr = document.getElementById("notes-drawer");
  const opening = dr.classList.contains("hidden");
  dr.classList.toggle("hidden");
  document.getElementById("btn-notes-toggle").classList.toggle("active", opening);
  if (opening) {
    try {
      const res = await api("/api/notes");
      document.getElementById("study-notes-textarea").value = res.notes || "";
    } catch (_) {}
  }
}

async function saveNotesNow() {
  const statusEl = document.getElementById("notes-save-status");
  try {
    const notes = document.getElementById("study-notes-textarea").value;
    await api("/api/notes", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ notes }) });
    if (statusEl) statusEl.textContent = "✓ Đã lưu ghi chú";
  } catch (err) {
    if (statusEl) statusEl.textContent = "Cần đăng nhập để lưu";
  }
}

document.getElementById("btn-notes-toggle").addEventListener("click", toggleNotesDrawer);
document.getElementById("btn-notes-close").addEventListener("click", toggleNotesDrawer);
document.getElementById("btn-notes-save").addEventListener("click", () => { saveNotesNow(); showToast("Đã lưu Sổ tay!"); });
document.getElementById("study-notes-textarea").addEventListener("input", () => {
  document.getElementById("notes-save-status").textContent = "Đang lưu...";
  clearTimeout(state.notesTimer);
  state.notesTimer = setTimeout(saveNotesNow, 900);
});

// ------------------------------------------------------------------ Auth & Settings

function openAuthModal(tab = "login", customHint = "") {
  switchAuthTab(tab);
  const errBox = document.getElementById("auth-error-box");
  if (errBox) { errBox.classList.add("hidden"); errBox.textContent = ""; }
  const hint = document.getElementById("auth-hint");
  if (hint && customHint) hint.textContent = customHint;
  else if (hint) hint.textContent = "Mỗi tài khoản có tiến độ XP, 6 chặng, bộ thẻ Ôn tập, Sổ tay và lịch sử chấm bài hoàn toàn riêng biệt.";
  const localBtn = document.getElementById("btn-local-admin-return");
  if (localBtn) localBtn.classList.toggle("hidden", !!state.auth.publicMode);
  openModal("auth-modal");
  setTimeout(() => document.getElementById(tab === "register" ? "auth-name" : "auth-username")?.focus(), 40);
}

function switchAuthTab(tab) {
  state.authTab = tab;
  document.getElementById("auth-tab-login")?.classList.toggle("active", tab === "login");
  document.getElementById("auth-tab-register")?.classList.toggle("active", tab === "register");
  document.getElementById("auth-register-extra")?.classList.toggle("hidden", tab !== "register");
  const btn = document.getElementById("btn-auth-submit");
  if (btn) btn.textContent = tab === "register" ? "Tạo tài khoản & Bắt đầu học" : "Đăng nhập";
  const errBox = document.getElementById("auth-error-box");
  if (errBox) errBox.classList.add("hidden");
}

async function submitAuthForm() {
  const errBox = document.getElementById("auth-error-box");
  errBox.classList.add("hidden");
  const username = (document.getElementById("auth-username").value || "").trim();
  const password = document.getElementById("auth-password").value || "";
  try {
    if (state.authTab === "register") {
      const name = (document.getElementById("auth-name").value || "").trim();
      const exam_type = document.getElementById("auth-exam-type").value;
      const target_band = parseFloat(document.getElementById("auth-target-band").value);
      await api("/api/auth/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, password, name, exam_type, target_band }),
      });
      showToast("🎉 Tạo tài khoản thành công! Tiến độ của bạn đã được kích hoạt.");
    } else {
      await api("/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, password }),
      });
      showToast("✓ Đăng nhập thành công!");
    }
    document.getElementById("auth-password").value = "";
    closeModal("auth-modal");
    state.curriculum = null;
    await loadHome();
    if (state.view === "roadmap") loadCurriculum().then(renderRoadmap);
    if (state.view === "review") loadReviewHub();
  } catch (err) {
    errBox.textContent = err.message;
    errBox.classList.remove("hidden");
  }
}

document.getElementById("open-auth-btn")?.addEventListener("click", () => openAuthModal("login"));
document.getElementById("btn-auth-submit")?.addEventListener("click", submitAuthForm);
document.getElementById("auth-password")?.addEventListener("keydown", (e) => { if (e.key === "Enter") submitAuthForm(); });
document.getElementById("btn-local-admin-return")?.addEventListener("click", async () => {
  try {
    await api("/api/auth/local-admin", { method: "POST" });
    closeModal("auth-modal");
    state.curriculum = null;
    await loadHome();
    showToast("✓ Đã quay lại tài khoản Chủ máy (Admin)!");
  } catch (err) {
    showToast(err.message);
  }
});

async function openSettingsModal() {
  if (!state.auth.authenticated) {
    openAuthModal("login");
    return;
  }
  const data = await api("/api/settings");
  const p = data.profile || {};
  const isAdmin = !!data.is_admin;
  document.getElementById("settings-modal-title").textContent = isAdmin ? "⚙ Tài khoản Quản trị & Cài đặt AI" : "👤 Hồ sơ Học viên của bạn";
  document.getElementById("set-account-badge").textContent = `${p.name || p.username} (@${p.username})${isAdmin ? " · Quản trị viên" : ""}`;
  const quota = data.ai_usage || { used: 0, limit: 15, unlimited: isAdmin };
  document.getElementById("set-ai-quota-hint").textContent = quota.unlimited
    ? "Quyền AI: Không giới hạn (Quản trị viên)"
    : `Lượt chấm AI hôm nay: ${quota.used} / ${quota.limit} lượt miễn phí`;

  document.getElementById("set-name").value = p.name || "Học viên IELTS";
  document.getElementById("set-exam-type").value = p.exam_type || "Academic";
  document.getElementById("set-target-band").value = Number(p.target_band || 5.5).toFixed(1);
  document.getElementById("set-cur-pw").value = "";
  document.getElementById("set-new-pw").value = "";

  const adminBox = document.getElementById("admin-ai-settings-section");
  if (isAdmin) {
    adminBox.innerHTML = `
      <div class="eyebrow coral" style="margin:0;">QUẢN TRỊ VIÊN · CẤU HÌNH GEMINI API</div>
      <label><span>Model Gemini (Khuyên dùng <strong>Gemini 3.5 Flash-Lite</strong> cho gói miễn phí):</span>
        <select id="set-model">${(data.available_models || []).map((m) =>
          `<option value="${esc(m.id)}" ${m.id === data.model ? "selected" : ""}>${esc(m.label)}</option>`
        ).join("")}</select>
      </label>
      <label class="inline-check">
        <input type="checkbox" id="set-prefetch-enabled" ${data.prefetch_enabled ? "checked" : ""} />
        <span>Bật tự soạn đề chạy ngầm (nên tắt nếu dùng gói miễn phí)</span>
      </label>
      <div id="admin-api-key-box">
        <label><span>Gemini API Key (<a href="https://aistudio.google.com/apikey" target="_blank" rel="noreferrer">Google AI Studio ↗</a>):</span>
          <input type="password" id="set-api-key" placeholder="AIzaSy... (để trống nếu giữ nguyên key cũ)" ${!data.can_edit_api_key ? "disabled" : ""} />
          <small class="muted" id="set-key-hint">${esc(data.has_api_key ? `Trạng thái: ${data.api_key_masked}` : "Chưa cấu hình API Key.")}</small>
        </label>
      </div>
    `;
    adminBox.classList.remove("hidden");
  } else {
    adminBox.innerHTML = "";
    adminBox.classList.add("hidden");
  }
  openModal("settings-modal");
}

document.getElementById("open-settings-btn").addEventListener("click", openSettingsModal);
document.getElementById("save-settings-btn").addEventListener("click", async () => {
  const payload = {
    name: document.getElementById("set-name").value.trim(),
    exam_type: document.getElementById("set-exam-type").value,
    target_band: parseFloat(document.getElementById("set-target-band").value),
  };
  if (state.auth.user?.is_admin) {
    payload.model = document.getElementById("set-model").value;
    payload.prefetch_enabled = document.getElementById("set-prefetch-enabled").checked;
    const keyEl = document.getElementById("set-api-key");
    if (!keyEl.disabled && keyEl.value.trim()) payload.api_key = keyEl.value.trim();
  }
  try {
    await api("/api/settings", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) });
    closeModal("settings-modal");
    loadHome();
    showToast("Đã lưu cài đặt!");
  } catch (err) {
    showToast(err.message);
  }
});

document.getElementById("btn-change-pw")?.addEventListener("click", async () => {
  const current_password = document.getElementById("set-cur-pw").value;
  const new_password = document.getElementById("set-new-pw").value;
  try {
    await api("/api/auth/change-password", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ current_password, new_password }),
    });
    document.getElementById("set-cur-pw").value = "";
    document.getElementById("set-new-pw").value = "";
    showToast("✓ Đã đổi mật khẩu thành công!");
  } catch (err) {
    showToast(err.message);
  }
});

document.getElementById("btn-logout-account")?.addEventListener("click", async () => {
  await api("/api/auth/logout", { method: "POST" });
  closeModal("settings-modal");
  for (const key of Object.keys(writingDrafts)) delete writingDrafts[key];
  state.writingData = {taskType:"Task 2", prompt:""};
  state.speakingData = null;
  if (state.lastUserAudioUrl) URL.revokeObjectURL(state.lastUserAudioUrl);
  state.lastUserAudioBlob = state.lastUserAudioUrl = null;
  state.curriculum = null;
  await loadHome();
  showToast("Đã đăng xuất khỏi tài khoản.");
});

// ------------------------------------------------------------------ Init

document.querySelectorAll(".nav-tab").forEach((b) => b.addEventListener("click", () => switchView(b.dataset.view)));
loadHome();
