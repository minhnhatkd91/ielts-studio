// Suggested starting points for whole topics. Individual words can span levels.
const learningLevels = {
  A1: "Làm quen",
  A2: "Củng cố",
  B1: "Ứng dụng",
  B2: "Học thuật"
};
const topicGroups = {
  vocab: [
    ["A1","Sinh hoạt",["vt-daily-16","vt-daily-17"]],
    ["A2","Giao tiếp thực tế",["vt-daily-18","vt-daily-19"]],
    ["B1","Học tập và đời sống",["vt-education","vt-work","vt-health","vt-sport","vt-travel","vt-society"]],
    ["B1","Môi trường sống",["vt-city","vt-tech","vt-environment","vt-verb-phrases"]],
    ["B2","Vấn đề xã hội",["vt-media","vt-crime","vt-gov"]],
    ["B2","Viết học thuật",["vt-task1","vt-task2"]]
  ],
  grammar: [
    ["A1","Dựng câu đầu tiên",["ms-29","ms-35","ms-36","ms-30","ms-32"]],
    ["A2","Danh từ và cách thay thế",["ms-31","ms-33","gr-01","gr-02"]],
    ["A2","Thời gian và câu hoàn chỉnh",["ms-37","ms-38","gr-04","ms-34"]],
    ["B1","Thì và động từ",["gr-03","gr-06","gr-10","gr-11"]],
    ["B1","Nối ý và câu phức",["gr-05","gr-07","gr-08","gr-13"]],
    ["B2","Diễn đạt học thuật",["gr-09","gr-12","gr-14","gr-15","gr-16"]]
  ]
};
const selectedLevel = {grammar:"A1", vocab:"A1"};

function learningItemsAll(track) {
  const cur = state.curriculum;
  const source = track === "vocab" ? cur.vocab_topics :
    [...cur.grammar_lessons, ...cur.microskills_lessons.filter(item => item.skill === "foundation")];
  const byId = new Map(source.map(item => [item.id,item]));
  const items = [];
  for (const [level,group,ids] of topicGroups[track]) {
    for (const id of ids) {
      if (!byId.has(id)) continue;
      items.push({...byId.get(id), levelHint:level, group});
      byId.delete(id);
    }
  }
  for (const item of byId.values()) items.push({...item, group:"Chủ đề khác", levelHint:""});
  return items;
}

function learningItems(track) {
  return learningItemsAll(track).filter(item => !selectedLevel[track] || item.levelHint === selectedLevel[track]);
}

function chooseLevel(track,level) {
  selectedLevel[track] = level;
  const first = learningItems(track)[0];
  if (!first) return;
  if (track === "grammar") selectGrammarLesson(first.id);
  else selectVocabTopic(first.id);
}

function levelPicker(track) {
  const all = learningItemsAll(track);
  const levels = [...Object.entries(learningLevels),["","Tất cả"]];
  return `<div class="level-picker">
    <strong>Chọn trình độ</strong>
    <div class="pill-tabs">${levels.map(([level,label]) => {
      const active = selectedLevel[track] === level;
      const count = level ? all.filter(x => x.levelHint === level).length : all.length;
      return `<button class="pill-tab ${active ? "active" : ""}" aria-pressed="${active}"
        onclick="chooseLevel('${track}','${level}')">${level ? `${level} ` : ""}${label} (${count})</button>`;
    }).join("")}</div>
    <small>Trình độ gợi ý cho từng chủ đề. Độ khó của từng từ và bài tập có thể khác nhau.</small>
    ${track === "vocab" ? `<label>Tra cứu trong tất cả trình độ
      <input type="search" placeholder="Nhập từ, nghĩa tiếng Việt hoặc cách diễn đạt tương đương" oninput="lookupVocabulary(this.value)">
      </label><div id="word-results" aria-live="polite"></div>` : `<details><summary>Ký hiệu ngữ pháp thường gặp</summary>
      <p>S = chủ ngữ · V = động từ · O = tân ngữ · N = danh từ · Adj = tính từ · Adv = trạng từ · Prep = giới từ.</p>
      <p>She (S) reads (V) books (O). V-ing là dạng thêm -ing, V2 là quá khứ đơn, V3 là quá khứ phân từ. Ví dụ write → wrote → written.</p></details>`}
    </div>`;
}

function lookupVocabulary(value) {
  const target = document.getElementById("word-results");
  const fold = text => text.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replaceAll("đ","d");
  const query = fold(value.trim());
  if (!query) { target.replaceChildren(); return; }
  const results = [];
  for (const topic of state.curriculum.vocab_topics) {
    for (const card of topic.cards) {
      const terms = [card.term,card.meaning_vi,...card.paraphrase].map(fold);
      if (terms.some(term => term.includes(query))) results.push({topic,card,exact:terms.includes(query)});
    }
  }
  results.sort((a,b) => Number(b.exact)-Number(a.exact));
  target.innerHTML = `<p>${results.length} kết quả${results.length>16 ? " · Hiển thị 16 kết quả đầu" : ""}</p>` +
    results.slice(0,16).map(({topic,card}) => `<details class="question-card">
      <summary>${esc(card.term)} · ${esc(card.meaning_vi)}</summary>
      <p>${esc(card.ipa)} · ${esc(card.pos_vi)} · ${esc(card.word_family)}</p>
      <p>Gần nghĩa tùy ngữ cảnh — ${esc(card.paraphrase.join(", "))}</p>
      ${card.examples.map(ex=>`<p>${esc(ex.en)}<br>${esc(ex.vi)}</p>`).join("")}
      <button class="btn btn-ghost" onclick="openWordTopic('${topic.id}','${card.id}')">Học thẻ trong ${esc(topic.title)}</button>
    </details>`).join("");
}

function openWordTopic(id,cardId) {
  selectedLevel.vocab = topicGroups.vocab.find(group => group[2].includes(id))?.[0] || "";
  selectVocabTopic(id);
  const index = state.fc.deck.findIndex(card => card.id === cardId);
  if (index >= 0) {
    state.fc.index = index;
    renderVocabTopicTrack();
  }
  document.querySelector(".fc-card")?.scrollIntoView({block:"center"});
}

function topicHeader(items,index) {
  const item = items[index];
  if (item.group === items[index-1]?.group) return "";
  return `<div class="stage-divider">${esc(item.levelHint)} · ${esc(item.group)}</div>`;
}

function paraphrasePractice(topic) {
  return `<div class="card"><h3>Nhớ từ qua cách diễn đạt khác</h3>
    <p>Đọc cụm gợi ý, đoán từ trong chủ đề rồi mở đáp án. Kiểm tra cách dùng trong câu trước khi thay từ.</p>
    ${topic.cards.flatMap(card => card.paraphrase.map(phrase => `<details class="question-card">
      <summary>${esc(phrase)}</summary><strong>${esc(card.term)} · ${esc(card.meaning_vi)}</strong>
      <p>${esc(card.examples[0].en)}<br>${esc(card.examples[0].vi)}</p>
    </details>`)).join("")}</div>`;
}
