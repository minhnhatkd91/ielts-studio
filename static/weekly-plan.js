const plan = {saved: [], preview: null, index: 0, busy: false, owner: null};
const weekLessons = [
  ["Nền câu và nguyên âm", "gr-01", "vt-education", "pr-01"],
  ["Thì, chủ vị và phụ âm", "gr-03", "vt-tech", "pr-02"],
  ["Nối câu và phát âm đuôi", "gr-05", "vt-health", "pr-03"],
  ["Mệnh đề, trọng âm và nối âm", "gr-07", "vt-travel", "pr-04"],
  ["Đọc tìm ý và dự đoán khi nghe", "gr-09", "ms-01", "bank"],
  ["So sánh số liệu trong Task 1", "gr-11", "vt-task1", "ms-04"],
  ["Phát triển lập luận trong Task 2", "gr-13", "vt-task2", "ms-06"],
  ["Nói có dẫn chứng và đọc bài dài", "gr-15", "ms-08", "reading"],
  ["Luyện đề dưới áp lực thời gian", "reading", "listening", "writing1"],
  ["Tổng ôn và kiểm tra bốn kỹ năng", "bank", "review", "exam"]
];
const week6Lessons = [
  ["drills:error_fix", "drills:dictation", "drills:translate"],
  ["drills:collocations", "listening", "speaking"],
  ["reading", "writing2", "review"],
  ["speaking", "writing1", "listening"],
  ["placement", "writing2", "speaking"]
];

function planType(weeks) {
  const id = weeks[0]?.tasks?.[0]?.id || "";
  if (id.startsWith("r10_")) return "10w";
  if (id.startsWith("r55_")) return "6w";
  return "personal";
}

function firstPending(weeks) {
  const index = weeks.findIndex(w => w.tasks?.some(task => !task.done));
  return index < 0 ? Math.max(0,weeks.length-1) : index;
}

function renderHomeRoadmap(weeks) {
  const owner = state.auth.user?.id ?? "guest";
  if (owner !== plan.owner || planType(weeks) !== planType(plan.saved)) {
    plan.index = firstPending(weeks);
    plan.preview = null;
  }
  plan.owner = owner;
  plan.saved = weeks;
  drawPlan();
}

function selectWeek(index) {
  plan.index = index;
  drawPlan();
  document.querySelector(".week-stop[aria-pressed=true]")?.focus({preventScroll:true});
}

function openWeekLesson(target) {
  if (target.startsWith("drills:")) {
    state.drillsSub = target.split(":")[1];
    openRoadmapTrack("drills");
    return;
  }
  const track = {gr:"grammar",vt:"vocab",pr:"pronunciation",ms:"microskills"}[target.split("-")[0]];
  if (track) {
    if (topicGroups[track]) selectedLevel[track] = topicGroups[track].find(group=>group[2].includes(target))?.[0] || "";
    if (track === "grammar") { state.activeGrammarId=target; state.grammarMode="theory"; }
    if (track === "vocab") { state.activeVocabTopicId=target; state.vocabMode="cards"; }
    if (track === "pronunciation") { state.activePronId=target; state.pronView="lesson"; }
    if (track === "microskills") state.activeMicroId=target;
    openRoadmapTrack(track);
  } else if (target === "exam") openPracticeExam();
  else if (["writing1","writing2","speaking","placement"].includes(target)) openAiTool(target);
  else if (target === "review") switchView("review");
  else {
    switchView("bank");
    document.getElementById("bank-search").value="";
    setBankFilter(target === "bank" ? "all" : target);
    setBankLevelFilter(plan.index >= 8 ? "Level 3" : plan.index === 7 ? "Level 2" : "Level 1");
  }
}

function weekTask(task,i) {
  const m10 = /^r10_w(\d+)_t(\d+)$/.exec(task.id);
  const m55 = /^r55_w(\d+)_t(\d+)$/.exec(task.id);
  const target = m10 ? weekLessons[Number(m10[1])-1]?.[Number(m10[2])]
    : (m55 ? week6Lessons[Number(m55[1])-1]?.[Number(m55[2])-1] : null);
  if (task.id === "r10_w1_t2") {
    return `<div class="week-task week-vocab ${task.done ? "finished" : ""}">
      <label><input type="checkbox" ${task.done ? "checked" : ""} ${plan.preview || plan.busy ? "disabled" : ""}
        onchange="toggleWeekTask(${i},this.checked)"><span>Học từ về trường học và công việc. Mỗi buổi chọn 5 thẻ, rồi thử ghép cách diễn đạt tương đương.</span></label>
      <div class="btn-group"><button onclick="openWeekLesson('vt-education')">1. Học tập</button>
      <button onclick="openWeekLesson('vt-work')">2. Công việc</button>
      <button onclick="openWeekLesson('vt-daily-18')">Ôn nền A2 trước</button></div></div>`;
  }
  const text = target === "exam" ? "Làm bộ luyện bốn kỹ năng có đồng hồ và xem lại các dạng hay sai." :
    task.text.replace(/(Bài|Chủ đề) \d\d[–\d &]* (?=Ngữ pháp|Từ vựng|Phát âm|Kỹ năng)/g,"");
  return `<div class="week-task ${task.done?"finished":""}">
    <label><input type="checkbox" ${task.done?"checked":""} ${plan.preview || plan.busy?"disabled":""}
      onchange="toggleWeekTask(${i},this.checked)"><span>${esc(text)}</span></label>
    ${target ? `<button onclick="openWeekLesson('${target}')" aria-label="Mở bài cho nhiệm vụ ${i+1}">Mở bài →</button>` : ""}
  </div>`;
}

function drawPlan() {
  const weeks = plan.preview || plan.saved;
  const preset = planType(weeks);
  const title = {"10w":"Chắc nền trong 10 tuần","6w":"Tăng tốc trong 6 tuần",personal:"Kế hoạch cá nhân"}[preset];
  const totals = weeks.map(w=>({total:w.tasks?.length || 0,done:w.tasks?.filter(t=>t.done).length || 0}));
  const total = totals.reduce((sum,w)=>sum+w.total,0);
  const done = totals.reduce((sum,w)=>sum+w.done,0);
  const percent = total ? Math.round(done*100/total) : 0;
  plan.index = Math.min(plan.index,Math.max(0,weeks.length-1));
  const index = plan.index;
  const week = weeks[index];
  const focus = preset === "10w" ? weekLessons[index]?.[0] || week?.focus : week?.focus;
  const active = firstPending(weeks);
  const disabled = plan.busy ? "disabled" : "";
  const choices = [["10w","10 tuần"],["6w","6 tuần"]];
  if (planType(plan.saved)==="personal" && plan.saved.length) choices.push(["personal","Cá nhân"]);
  document.getElementById("home-roadmap-list").innerHTML = `
    <div class="plan-head">
      <div class="plan-ring" style="--progress:${percent}%"><b>${percent}%</b></div>
      <div class="plan-name">
        <div class="eyebrow mint">${plan.preview ? "Xem trước lộ trình" : "Lộ trình của bạn"}</div>
        <h2>${title}</h2>
        <span>${done}/${total} nhiệm vụ · ${total && done===total ? "Đã hoàn thành" : esc(weeks[active]?.week || "Chọn kế hoạch")}</span>
      </div>
      <div class="pace-switch" role="group" aria-label="Chọn tốc độ học">
        ${choices.map(([id,label])=>`<button ${disabled} aria-pressed="${preset===id}" onclick="previewPace('${id}')">${label}</button>`).join("")}
      </div>
    </div>
    ${plan.preview ? `<div class="plan-preview">Đang xem thử. Áp dụng sẽ thay kế hoạch hiện tại.
      <button class="btn btn-ghost" onclick="previewPace('${planType(plan.saved)}')" ${disabled}>Quay lại</button>
      <button class="btn btn-mint" onclick="applyPace()" ${disabled}>Áp dụng lộ trình</button></div>` : ""}
    ${week ? `<nav class="week-line" aria-label="Các tuần trong lộ trình">
      ${weeks.map((w,i)=>{
        const count=totals[i];
        const complete=count.total>0 && count.done===count.total;
        return `<button class="week-stop ${complete ? "complete" : ""}" aria-pressed="${index===i}"
          aria-label="${esc(w.week)}, ${count.done} trên ${count.total} nhiệm vụ" onclick="selectWeek(${i})">
          <span>${complete ? "✓ " : ""}${esc(String(w.week || i+1).replace(/^Tuần\s*/i,""))}</span>
          <small>${count.done}/${count.total}</small>
        </button>`;
      }).join("")}
    </nav>
    <div class="week-detail">
      <div class="week-focus">
        <div class="eyebrow">${esc(week.week)}${index===active && done<total ? " · Đang học" : ""}</div>
        <h3>${esc(focus || week.week)}</h3>
        <div class="week-meter"><i style="width:${100*totals[index].done/Math.max(1,totals[index].total)}%"></i></div>
        <span>Đã xong ${totals[index].done} trong ${totals[index].total} nhiệm vụ</span>
        <div class="week-arrows">
          <button aria-label="Tuần trước" onclick="selectWeek(${index-1})" ${index===0?"disabled":""}>←</button>
          <button aria-label="Tuần sau" onclick="selectWeek(${index+1})" ${index===weeks.length-1?"disabled":""}>→</button>
        </div>
      </div>
      <div class="week-tasks">${(week.tasks||[]).map(weekTask).join("")}</div>
    </div>` : "<p>Chọn số tuần hoặc kiểm tra trình độ để bắt đầu.</p>"}
    <div class="plan-foot">
      <span>${state.auth.authenticated ? "Đánh dấu từng nhiệm vụ khi bạn học xong." : "Đăng nhập để lưu tiến độ theo tuần."}</span>
      <button onclick="showClasses()">Vào lớp học →</button>
    </div>`;
}

async function updatePlan(action) {
  if (plan.busy) return;
  plan.busy=true;
  document.querySelectorAll("#weekly-plan input,#weekly-plan button").forEach(el=>el.disabled=true);
  try { await action(); }
  catch(error) { showToast(error.message); }
  finally { plan.busy=false; drawPlan(); }
}

function previewPace(preset) {
  if (preset===planType(plan.preview || plan.saved)) return;
  return updatePlan(async()=>{
    plan.preview = preset===planType(plan.saved) ? null : await api("/api/roadmap/preview/"+preset);
    plan.index=firstPending(plan.preview || plan.saved);
  });
}

function applyPace() {
  if (!plan.preview) return;
  if (!state.auth.authenticated) return openAuthModal("login");
  if (plan.saved.length && !confirm("Thay kế hoạch hiện tại? Các dấu hoàn thành trong lộ trình cũ sẽ bị xóa.")) return;
  return updatePlan(async()=>{
    const result=await api("/api/roadmap/preset",{method:"POST",headers:{"Content-Type":"application/json"},
      body:JSON.stringify({preset:planType(plan.preview)})});
    plan.saved=result.roadmap;
    plan.preview=null;
    plan.index=firstPending(plan.saved);
    document.getElementById("home-diagnosis-box").classList.add("hidden");
    showToast("Đã lưu lộ trình mới.");
  });
}

async function toggleWeekTask(index,done) {
  if (!state.auth.authenticated) { drawPlan(); openAuthModal("login"); return; }
  const task=plan.saved[plan.index].tasks[index];
  await updatePlan(async()=>{
    const result=await api("/api/roadmap/toggle",{method:"POST",headers:{"Content-Type":"application/json"},
      body:JSON.stringify({task_id:task.id,done})});
    plan.saved=result.roadmap;
  });
  document.querySelectorAll(".week-task input")[index]?.focus({preventScroll:true});
}
