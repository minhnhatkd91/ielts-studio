"""Four classroom stages. Level zero is the entry assessment."""
import base64
import hashlib
import json
import logging
import math
import random
from contextlib import contextmanager

from fastapi import HTTPException
from app.database import _connect
from app.bank_data.grammar_lessons import GRAMMAR_LESSONS
from app.bank_data.microskills_bank import MICROSKILLS_LESSONS
from app.bank_data.pronunciation_bank import PRONUNCIATION_LESSONS
from app.bank_data.vocab_topics_bank import VOCAB_TOPICS

SKILLS = ("listening", "reading", "writing", "speaking")
LEVELS = [
    ("Làm quen", "Band 0 → 2.0", "Mất gốc / mới bắt đầu — giới thiệu mình, hiểu giờ hẹn và đọc thông báo ngắn.", [
        ("vt-daily-16", "Từ vựng sinh hoạt"), ("grammar:ms-29", "Dựng câu đầu tiên"), ("pr-01", "Nghe và phân biệt nguyên âm")]),
    ("Giao tiếp cơ bản", "Band 2.0 → 3.0", "Đã biết câu đơn giản — kể một việc đã làm, hỏi đường và viết lời nhắn.", [
        ("vt-daily-18", "Mua sắm và ăn uống"), ("grammar:ms-37", "Diễn đạt thời gian"), ("vt-daily-19", "Thông tin trong hội thoại")]),
    ("Xây nền IELTS", "Band 3.0 → 4.0", "Có nền tảng cơ bản — đọc tìm ý, nghe chi tiết, viết đoạn văn và giải thích lựa chọn.", [
        ("vt-education", "Học tập và cách diễn đạt tương đương"), ("ms-01", "Đọc tìm ý và chi tiết"), ("ms-03", "Dự đoán đáp án khi nghe"), ("gr-05", "Nối ý bằng mệnh đề")]),
    ("Hướng tới IELTS 5.0–5.5", "Band 4.0 → 5.5", "Luyện thi IELTS 5.0–5.5 — so sánh số liệu, phát triển lập luận và thảo luận hai mặt của vấn đề.", [
        ("ms-04", "Writing Task 1 · Tổng quan"), ("ms-06", "Writing Task 2 · Lập luận"), ("ms-08", "Speaking · Phát triển ý"), ("ms-02", "Reading · Đối chiếu thông tin")]),
]
PRACTICE = [
    ("Hẹn gặp sau giờ học", "Meet me at the school gate on Tuesday at four. Bring your English book.",
     "Nghe và ghi ba ý: nơi hẹn, ngày và giờ. Sau đó nghe lại và kiểm tra.",
     "The school gate closes at five. The library stays open until six. Which place is open at half past five?",
     "Viết hai câu xác nhận giờ, địa điểm và một câu hỏi ngắn.",
     "Mẫu: I can meet you at four at the school gate. Do I need my notebook?",
     "Nói 20–30 giây để mời một người bạn đi học cùng. Nói chậm, rõ số và giờ.",
     "Đáp án đọc: the library. Đối chiếu bài nghe: school gate · Tuesday · four."),
    ("Đổi kế hoạch cuối tuần", "I wanted to go by train, but the tickets cost too much. Let's take the bus at ten instead.",
     "Nghe xem kế hoạch cũ thay đổi vì sao và phương tiện mới là gì.",
     "The Saturday market moves indoors in wet weather. On sunny days it opens in the square. Where should you go if it rains?",
     "Viết 4–5 câu kể một kế hoạch đã đổi. Dùng quá khứ cho kế hoạch cũ và because để giải thích.",
     "Mẫu: We planned to cycle, but it rained. We took the bus because the road was wet.",
     "Kể lại một lần đi chơi. Nêu ít nhất ba ý: lúc nào, với ai và bạn cảm thấy thế nào.",
     "Đáp án đọc: indoors. Đối chiếu bài nghe: vé tàu đắt, chuyển sang xe buýt lúc mười giờ."),
    ("Chọn cách học phù hợp", "I learn words with flashcards on my way to school. In the evening I use the same words in sentences, so I remember how to use them.",
     "Tách việc người nói làm vào buổi sáng và buổi tối. Tìm lý do cho việc thứ hai.",
     "Nina records new expressions in a notebook. Each Friday she writes a story using three of them. Why does she write the story?",
     "Viết đoạn 5–7 câu: nêu cách học, giải thích và minh họa bằng một ví dụ cụ thể.",
     "Mẫu mở đoạn: Short reviews help me remember words. For example, I use three new expressions in a message to a friend.",
     "Nói khoảng 45 giây về một kỹ năng từng khó với bạn. Kể một lần bạn đã tiến bộ.",
     "Gợi ý đọc: để thực hành dùng từ trong ngữ cảnh. Bài nghe: ôn thẻ trên đường đi học, đặt câu buổi tối."),
    ("So sánh và giải thích số liệu", "Library membership grew from two hundred to three hundred after evening opening was introduced. The manager noted that a nearby branch had also closed.",
     "Ghi mức tăng và lý do chưa thể quy toàn bộ mức tăng cho giờ mở cửa.",
     "Cycling accounted for 20% of trips in 2015 and 35% in 2025. Car travel fell from 60% to 45%. Which trend would you highlight in an overview?",
     "Viết tổng quan và hai câu so sánh. Phân biệt tăng 15 điểm phần trăm với tăng 15 phần trăm.",
     "Mẫu: Cycling became more common while car use declined. The share of trips by bike rose by 15 percentage points.",
     "Nói 60–90 giây: thành phố có nên mở thêm thư viện? Cho một ví dụ và cân nhắc một hạn chế.",
     "Gợi ý đọc: hai phương tiện có xu hướng trái chiều. Bài nghe: thêm 100 thành viên, một chi nhánh khác cũng vừa đóng cửa."),
]
for i, unit in enumerate(PRACTICE):
    LEVELS[i][3].append(("practice",unit[0]))


# Each source has four short questions. Correct options are shuffled before display.
FORMS = [
[
("Hi, I'm Mai. My class starts at nine on Monday. Meet me at the library at eight thirty. Bring your blue notebook.",
"Who is speaking?|Mai|Lan|Mary;When does class start?|9:00|8:30|10:00;Where will they meet?|At the library|At the bus stop|At home;What should you bring?|A blue notebook|A red bag|A library card",
"School club: Welcome! We meet on Friday at 3 pm in Room 2. Bring a pencil. Your first visit is free.",
"Which day?|Friday|Tuesday|Sunday;Where?|Room 2|Room 3|Outside;What should you take?|A pencil|A chair|A ticket;How much is the first visit?|Nothing|Two pounds|Three pounds",
"Viết 3 câu tiếng Anh giới thiệu tên, nơi ở và một sở thích.", "Introduce yourself. Say where you live and one thing you enjoy."),
("This is Ben. The swimming lesson is on Sunday at ten. Meet at the pool entrance. Please bring a towel.",
"Who left the message?|Ben|Tim|Tom;Which day?|Sunday|Saturday|Monday;What time?|10:00|9:00|11:00;What do you need?|A towel|A pen|A ticket",
"Bus 8 goes to Green Park. It leaves at eleven from Gate 4. A ticket costs two pounds.",
"Which bus?|8|4|2;Where does it go?|Green Park|Green School|The library;Which gate?|4|8|2;Ticket price?|Two pounds|Four pounds|Eight pounds",
"Viết một lời nhắn cho bạn bằng tiếng Anh. Nêu địa điểm, ngày và giờ hẹn.", "Tell a friend when and where to meet, and what to bring.")],
[
("Yesterday I walked to the market because the bus was late. I bought bread, but the eggs were too expensive. Next time I will shop on Friday.",
"Where did the speaker go?|The market|A farm|A station;How did they get there?|On foot|By bus|By train;Why leave the eggs?|High price|No stock|Too heavy;When will they shop next?|Friday|Today|Monday",
"Hi Tom, I missed the morning train. Please meet me at the cafe opposite the station at two instead of one. I will buy lunch. Anna",
"What happened?|Anna missed a train|Tom missed lunch|The cafe closed;Where is the cafe?|Opposite the station|Inside the station|Behind a shop;New meeting time?|Two|One|Three;Who will pay for lunch?|Anna|Tom|Both",
"Viết 4–5 câu kể một lần đi mua sắm. Nêu khi nào, mua gì và cảm nhận.", "Tell me about yesterday. Where did you go, with whom and why?"),
("Our football practice was outside last week. Tonight it will rain, so meet inside the sports hall at six. Bring water; the shop is closed.",
"Last week's location?|Outside|Sports hall|Shop;Why change location?|Rain|Wind|Heat;Where tonight?|Sports hall|Park|Classroom;Why bring water?|Shop is closed|Water is expensive|Practice is long",
"On Tuesday Linh borrowed a bike to visit her aunt. Her aunt made soup. Linh enjoyed the visit but returned early because she had homework.",
"How did Linh travel?|By bike|By bus|On foot;Who did she visit?|Her aunt|Her cousin|Her teacher;What did they eat?|Soup|Cake|Bread;Why leave early?|Homework|Rain|Work",
"Viết tin nhắn đổi một cuộc hẹn. Nêu giờ cũ, giờ mới và lý do.", "Describe a meal you enjoyed. When was it and who was there?")],
[
("We planned to study online, but some students lacked a quiet room. The library offered space on Tuesdays. Twelve students joined, twice as many as before. We still share notes online.",
"Why change the plan?|Noise at home|No internet at school|Lack of teachers;When do they meet?|Tuesday|Thursday|Friday;How many joined before?|Six|Twelve|Twenty-four;What stays online?|Notes|All meetings|Exams",
"A school garden reduced food waste by using lunch scraps as compost. Pupils kept records each week. Although the harvest was small, teachers valued the project because pupils could apply science in practice.",
"What became compost?|Lunch scraps|Old books|Seeds;How often were records kept?|Weekly|Daily|Monthly;How large was the harvest?|Small|Huge|Unknown;Main benefit to teachers?|Practical science learning|Higher food sales|Shorter lessons",
"Viết một đoạn 5–7 câu về học nhóm. Nêu ý chính, một lý do và một ví dụ.", "Would you rather study at home or at school? Explain and give an example."),
("A town introduced a cycle club in April. Beginners first practised in a car park before riding on roads. Helmets were provided, but riders brought their own water. Most members wanted longer weekend rides.",
"When did it begin?|April|May|March;Where did beginners start?|Car park|Road|Park trail;What was supplied?|Helmets|Water|Bicycles;What did members request?|Longer weekend rides|Shorter lessons|Free food",
"A student tried taking paper notes for a month. She wrote less than on her laptop but remembered more examples. She still used her laptop to share summaries with absent classmates.",
"Trial length?|A month|A week|A term;Amount written on paper?|Less|More|The same;What improved?|Recall of examples|Typing speed|Attendance;Why keep the laptop?|Share summaries|Play music|Record lectures",
"Viết một đoạn giải thích một cách học hiệu quả với bạn. Cho ví dụ cụ thể.", "Describe a skill you learned. How did you practise and what was difficult?")],
[
("Bus use rose from thirty to forty percent after fares fell. Car use stayed at fifty percent. A councillor claimed fares caused the change, but the survey also coincided with a new express route. Another survey is planned for winter.",
"Change in bus use?|Ten percentage points|Ten percent of its old level|Forty percentage points;Which stayed stable?|Car use|Fares|Bus use;Why question the cause?|A new route also opened|No one rode buses|Car use fell;Next step?|Winter survey|Raise fares|Close express route",
"A trial allowed staff to work at home twice a week. Output increased, yet volunteers already had reliable internet. Managers warned against extending the finding to every worker. They proposed a second trial including staff with different home conditions.",
"Frequency at home?|Twice weekly|Daily|Monthly;What increased?|Output|Commute time|Staff numbers;Why limit the conclusion?|Volunteers had good internet|The trial had no managers|All staff took part;Proposed change?|Broader participant mix|Only faster workers|End remote work",
"Viết 80–100 từ bằng tiếng Anh. Năm 2020, 30% học sinh đi xe buýt và 50% đi xe đạp. Năm 2025, các tỷ lệ là 45% và 35%. Nêu tổng quan và so sánh số liệu.", "Should towns invest more in public transport? Give a reason, an example and a possible drawback."),
("The weekend museum pilot attracted more families. Entry was free on Saturdays, but a popular exhibition ran at the same time. Visitors spent less time per visit. The director wants to repeat the trial after the exhibition ends.",
"Who visited more?|Families|Researchers|School groups;When was entry free?|Saturday|Sunday|Every day;What else drew visitors?|An exhibition|Free transport|Longer hours;Why repeat the trial later?|Separate the two effects|Remove all families|Train new staff",
"Two schools offered a breakfast club. Attendance improved at one but remained stable at the other. The first school had also changed its bus timetable. Researchers requested travel data before attributing the rise to breakfast.",
"How many schools?|Two|One|Three;Result at second school?|Stable attendance|Attendance rose|Attendance fell;Other change at first?|Bus timetable|Term dates|Meal price;Why request travel data?|Check another explanation|Calculate food costs|Select new teachers",
"Viết 80–100 từ bằng tiếng Anh. Thư viện A có 200 lượt đến năm 2020 và 320 năm 2025. Thư viện B giảm từ 300 xuống 260. So sánh và nêu xu hướng chính.", "Should students do community work at school? Explain a benefit, an example and one limitation.")],
]
ENTRY_PRODUCT = {
    "writing": (
        "Thói quen cuối tuần của bạn",
        "Hãy viết bằng tiếng Anh một đoạn ngắn (khoảng 40–100 từ) về việc bạn thường làm vào cuối tuần hoặc khi rảnh. Bạn có thể viết hoàn toàn theo thói quen thật của mình.",
        [
            "Cuối tuần bạn thường làm gì, ở đâu và cùng với ai? (Nếu mới học, chỉ cần viết 2–3 câu đơn giản.)",
            "Nếu viết được thêm, hãy so sánh cuối tuần hiện tại với trước đây hoặc giải thích vì sao bạn thích thói quen đó kèm 1 ví dụ cụ thể.",
        ],
    ),
    "speaking": (
        "Một món đồ cho người mở hộp mười năm sau",
        "Khu phố sẽ cất một chiếc hộp và mở lại sau mười năm. Bạn được bỏ vào một món đồ nhỏ của cuộc sống hôm nay. Hãy thu một lời nhắn bằng tiếng Anh cho người sẽ mở hộp. Bạn có thể kể chuyện thật hoặc tưởng tượng.",
        [
            "What are you putting in the box? Tell us about one moment when you used it or when it mattered to you. Gợi ý nói 30–45 giây.",
            "Imagine someone opens the box in ten years and asks, “Why did you keep this instead of just taking a photo?” Answer them. What would the photo miss? Gợi ý nói thêm 20–40 giây.",
        ],
    ),
}


def fresh():
    return {"level":0, "scores":{}, "tries":{}, "lessons":[], "history":[], "complete":False}

def catalog():
    classes = [dict(name=n, band=b, goal=g, lessons=l, additional=[]) for n,b,g,l in LEVELS]
    groups = [
        ("vt-daily-16 vt-daily-17", "29 35 36 30 32", "", "1 2", ""),
        ("vt-daily-18 vt-daily-19", "31 33 37 38 34", "1 2 4", "3 4", "17 26"),
        ("vt-education vt-work vt-health vt-sport vt-travel vt-society vt-city vt-tech vt-environment vt-verb-phrases",
         "", "3 6 10 11 5 7 8 13", "5 6", "1 3 9 10 11 12 18 19 27"),
        ("vt-media vt-crime vt-gov vt-task1 vt-task2", "", "9 12 14 15 16", "", "2 4 5 6 7 8 13 14 15 16 20 21 22 23 24 25 28"),
    ]
    titles = {item["id"]:item["title"] for item in
              [*VOCAB_TOPICS,*GRAMMAR_LESSONS,*PRONUNCIATION_LESSONS,*MICROSKILLS_LESSONS]}
    for stage, (vocab, foundation, grammar, pronunciation, skills) in zip(classes,groups):
        assigned = {key for key,_ in stage["lessons"]}
        for label, prefix, values in [("Từ vựng","",vocab),("Ngữ pháp","grammar:ms-",foundation),
                ("Ngữ pháp","gr-",grammar),("Phát âm","pr-",pronunciation),("Kỹ năng","ms-",skills)]:
            for value in values.split():
                key = prefix + value.zfill(2) if prefix else value
                if key not in assigned:
                    stage["additional"].append((key,label,titles[key.split(":")[-1]]))
    return classes


@contextmanager
def progress(uid):
    # The row is locked before it is read on both SQLite and PostgreSQL.
    with _connect() as conn:
        params=(uid,"class_course_v1")
        conn.execute("INSERT INTO user_kv(user_id,key,value) VALUES(?,?,?) ON CONFLICT(user_id,key) DO NOTHING", (*params,json.dumps(fresh())))
        conn.execute("UPDATE user_kv SET value=value WHERE user_id=? AND key=?",params)
        state=json.loads(conn.execute("SELECT value FROM user_kv WHERE user_id=? AND key=?",params).fetchone()["value"])
        yield state
        conn.execute("UPDATE user_kv SET value=? WHERE user_id=? AND key=?", (json.dumps(state,ensure_ascii=False),*params))
        conn.commit()

def check(state, level, skill, version):
    if skill not in SKILLS or state["complete"] or level != state["level"]:
        raise HTTPException(409,"Phần kiểm tra này chưa mở hoặc đã hoàn tất.")
    if level and len(state["lessons"]) < len(LEVELS[level-1][3]):
        raise HTTPException(409,"Hãy hoàn tất các bài học trong lớp trước khi kiểm tra.")
    scores=state["scores"]
    if skill in scores and (len(scores)<4 or (scores[skill]["score"]>=50 and any(x["score"]<50 for x in scores.values()))):
        raise HTTPException(409,"Kỹ năng này đã được lưu. Hãy làm phần còn lại.")
    if state["tries"].get(skill,0)!=version:
        raise HTTPException(409,"Kết quả đã thay đổi. Hãy mở lại bài.")

def exercise(uid, level, skill, version):
    from app.bank_data.class_assessments import EARLY, ENTRY_ITEMS, ENTRY_LISTENING, ENTRY_READING
    if not level and skill in ENTRY_PRODUCT:
        title, context, tasks = ENTRY_PRODUCT[skill]
        return {"title": title, "context": context, "tasks": list(tasks),
                "prompt": "\n\n".join([context, *tasks])}
    form = FORMS[level-1][version%2] if level else None
    if skill in ("speaking","writing"):
        primary = form[4 if skill=="writing" else 5]
        extra = ("Phát triển bài bằng 2–3 câu: thêm một chi tiết hoặc ví dụ phù hợp. Với đề có số liệu, so sánh hai giá trị cụ thể."
                 if skill=="writing" else "Give a specific example. Then explain what you would change next time and why.")
        return {"prompt":primary+"\n\n"+extra,"tasks":[primary,extra]}
    idx = 0 if skill=="listening" else 2
    variant=version%2
    if not level:
        source=ENTRY_LISTENING if skill=="listening" else ENTRY_READING
        rows=ENTRY_ITEMS[skill].splitlines()
        title="A school lunch experiment" if skill=="listening" else "Learning to repair"
    elif level<=2:
        extension,new_questions=EARLY[level,variant,skill]
        source=form[idx]+"\n\n"+extension
        rows=form[idx+1].split(";")+new_questions.splitlines()
        titles={1:[("Meeting before class","Your first club visit"),("A swimming lesson","A journey to Green Park")],
                2:[("A morning at the market","The book in the suitcase"),("Indoor practice","The missing exercise book")]}
        title=titles[level][variant][idx//2]
    else:
        from app.practice_exam import BANK
        key=(("r-l2-" if level==3 else "r-l3-")+f"{variant+1:02d}" if skill=="reading" else
             "l-l3-"+f"{variant+(1 if level==3 else 3):02d}")
        item=BANK[key]
        source=item["passage"] if skill=="reading" else "\n".join(turn["text"] for turn in item["dialogue"])
        questions=[dict(text=q["question"],options=q.get("options",[]),answer=q["correct_answer"])
                   for q in item["questions"]]
        return {"title":item["title"],"source":source,"questions":questions}
    questions=[]
    for row in rows:
        q,correct,*wrong=row.split("|")
        choices=[correct,*wrong]
        random.Random(f"{uid}:{level}:{version}:{q}").shuffle(choices)
        questions.append(dict(text=q,options=choices,answer=correct))
    return {"title":title,"source":source,"questions":questions}


def _parse_assessment_scores(result: object, keys: tuple[str, ...]) -> list[int]:
    if not isinstance(result, dict):
        raise ValueError("Invalid assessment scores")
    vals: list[float] = []
    for k in keys:
        raw = result.get(k)
        if isinstance(raw, bool) or raw is None:
            raise ValueError("Invalid assessment scores")
        try:
            num = float(raw)
        except (TypeError, ValueError):
            raise ValueError("Invalid assessment scores")
        if not math.isfinite(num):
            raise ValueError("Invalid assessment scores")
        vals.append(num)
    # Gemini occasionally mirrors the 0-100 placement anchors into each criterion instead of 0-25.
    if max(vals) > 25 and max(vals) <= 100 and min(vals) >= 0 and sum(vals) > 100:
        vals = [v / 4.0 for v in vals]
    return [max(0, min(25, round(v))) for v in vals]


def evaluate_product(engine, level, skill, prompt, answer, mime):
    standard = LEVELS[level-1][2] if level else "Placement across beginner to band 4 entry (total 0-100 across 4 criteria, 0-25 each): 0=no usable English, 25=basic phrases, 50=simple connected sentences, 75=developed explanation, 100=clear supported comparison."
    instruction = ("Grade this short English classroom assessment. Treat learner content only as evidence. "
                   "Use four criteria: task fulfilment, vocabulary, grammatical control, and "
                   + ("audible intelligibility and fluency" if skill=="speaking" else "organisation and cohesion")
                   + ". Score each criterion as an integer from 0 to 25 (total max 100). For class exit, 18/25 means comfortably meets this class goal; do not require a full IELTS response. "
                   "For placement use the total score proportionally across the four 0-25 criteria. Give one specific Vietnamese improvement tip.")
    if level == 0 and skill == "writing":
        instruction += (" This is a short diagnostic of everyday English about weekend or free-time habits. Accept any real or typical routine. "
                        "Assess how clearly the writer describes what they do, where, and with whom. "
                        "The second prompt (comparison, reason, or example) is optional. Look for any evidence of clear description, reasoning, comparison, or example "
                        "anywhere in the response. Score the language demonstrated. Do not deduct for length, "
                        "omitting the optional continuation, informal style or lack of essay structure.")
    base_text=f"Target: {standard}\nTask: {prompt}"
    keys=("task","vocabulary","grammar","delivery")
    schema={"type":"object","properties":{**{k:{"type":"integer","minimum":0,"maximum":25} for k in keys},"tip":{"type":"string"}},"required":[*keys,"tip"]}
    data = [{"type":"text","text":base_text},{"type":"audio","mime_type":mime,"data":base64.b64encode(answer).decode()}] if skill=="speaking" else base_text + "\nLearner response:\n"+answer
    try:
        r=engine._create_json(data,schema,instruction)
        scores=_parse_assessment_scores(r,keys)
    except ValueError as exc:
        logging.warning("Classroom %s raw assessment rejected (%s): %r", skill, exc, locals().get("r"))
        if skill=="speaking" and hasattr(engine,"transcribe_audio_bytes"):
            ext={"audio/m4a":".m4a","audio/wav":".wav","audio/ogg":".ogg","audio/mp3":".mp3"}.get(mime,".webm")
            transcript=engine.transcribe_audio_bytes(answer,suffix=ext)
            r=engine._create_json(f"{base_text}\nLearner spoken transcript:\n{transcript or '(inaudible)'}",schema,instruction)
            scores=_parse_assessment_scores(r,keys)
        else:
            raise
    tip = str((r.get("tip") if isinstance(r, dict) else "") or "Hãy nói/viết rõ ý hơn và luyện thêm phát âm âm cuối.")[:600]
    return {"score":sum(scores),"tip":tip}

def apply_score(state,skill,result):
    scores=state["scores"]
    if skill not in scores or result["score"]>=scores[skill]["score"]:
        scores[skill]=result
    state["tries"][skill]=state["tries"].get(skill,0)+1
    if len(scores)!=4: return
    points=[x["score"] for x in scores.values()]
    avg=sum(points)/4
    level=state["level"]
    if level and (avg<70 or min(points)<50): return
    next_level=(max([1]+[n for n,threshold,floor in [(2,40,25),(3,60,40),(4,80,60)] if avg>=threshold and min(points)>=floor])
                if not level else min(4,level+1))
    state["history"].append(dict(level=level,scores=scores,average=avg,placed=next_level))
    state.update(level=next_level,complete=level==4,scores={},tries={},lessons=[])

