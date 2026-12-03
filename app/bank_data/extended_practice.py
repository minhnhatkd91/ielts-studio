"""Original short practice sets. Evidence is copied from the matching source."""
from __future__ import annotations


def reading(key, title, paragraphs, rows):
    passage = "\n\n".join(f"{letter}. {body}" for letter, body in zip("ABCDE", paragraphs))
    questions = []
    for number, (kind, prompt, options, answer, quote, note) in enumerate(rows, 1):
        questions.append(dict(id=str(number), qtype=kind, question=prompt, options=options,
                              correct_answer=answer, evidence_quote=quote, explanation_vi=note))
    return dict(seed_key=key, skill="reading", subtype="Academic",
                payload=dict(title=title, passage=passage, questions=questions, key_vocab=[],
                             level="Level 2", level_label=f"Luyện dạng bài · {len(rows)} câu",
                             word_count=len(passage.split())))


HEADINGS = ["A cheaper source of power", "An unexpected barrier", "Testing a different timetable",
            "Who benefited most?", "A proposal for the future"]
VIEWS = ["YES", "NO", "NOT GIVEN"]
PEOPLE = ["Lin", "Omar", "Patel"]
ENDS = ["were easier to repair.", "needed a staff member nearby.",
        "could be returned after closing.", "were rarely borrowed."]

LIBRARY = reading("skills-library", "A library of things · Headings, information and opinions", [
    "When Northgate Library began lending tools, its director expected the deposit to put people off. Yet even after she removed the fee, few tools left the building. Interviews revealed that most residents finished work after the desk closed. Several had taken time off to collect a drill only to find it unavailable.",
    "For six weeks the team moved two morning shifts to the evening. The number of hours worked stayed the same. A volunteer counted visitors, while staff recorded loans separately. Visits rose only slightly, but the number of tools borrowed doubled. The team also installed a locker for returns.",
    "The biggest increase was among hospital workers. Retired residents, by contrast, borrowed slightly fewer items. Some missed their regular morning visit, a loss that the total figures concealed. A local newspaper described the trial as a success for everyone.",
    "In my view, the newspaper went too far. The library should keep one late evening but restore a morning session. It would be a mistake to buy more tools before finding out how often people leave empty-handed. A simple waiting list could answer that question."
], [
    ("Matching Headings","Choose a heading for A.",HEADINGS,HEADINGS[1],"most residents finished work after the desk closed","Trở ngại thực tế là giờ mở cửa, dù ban đầu giám đốc nghi ngờ tiền cọc."),
    ("Matching Headings","Choose a heading for B.",HEADINGS,HEADINGS[2],"moved two morning shifts to the evening","Thay đổi ca làm là thử nghiệm chính. Tủ trả đồ chỉ là chi tiết."),
    ("Matching Headings","Choose a heading for C.",HEADINGS,HEADINGS[3],"biggest increase was among hospital workers","Đoạn so sánh tác động lên hai nhóm."),
    ("Matching Headings","Choose a heading for D.",HEADINGS,HEADINGS[4],"should keep one late evening","Should báo hiệu đề xuất."),
    ("Matching Information","Which paragraph mentions two different measures of demand?",list("ABCD"),"B","counted visitors, while staff recorded loans separately","Đếm khách và ghi lượt mượn là hai chỉ số."),
    ("Matching Information","Where does a change in price fail to solve a problem?",list("ABCD"),"A","even after she removed the fee, few tools left the building","Miễn phí vẫn ít người mượn."),
    ("Yes/No/Not Given","Does the writer agree that everyone gained from the trial?",VIEWS,"NO","the newspaper went too far","Tác giả bác nhận định của báo. Một số người mất buổi sáng quen thuộc."),
    ("Yes/No/Not Given","The writer favours collecting evidence before buying equipment.",VIEWS,"YES","before finding out how often people leave empty-handed","Tác giả muốn đo nhu cầu chưa được đáp ứng trước khi mua."),
    ("Yes/No/Not Given","The writer prefers an online waiting list to a paper one.",VIEWS,"NOT GIVEN","A simple waiting list could answer that question","Có đề xuất danh sách chờ nhưng không so sánh hai hình thức."),
    ("Sentence Completion","Write ONE WORD. Staff installed a ____ for returns.",[],"locker","installed a locker for returns","Sau a cần danh từ số ít."),
])

WATER = reading("skills-water", "Collecting fog · Matching, summary, table and diagram", [
    "A coastal school set up a trial to collect water from fog. Lin, a physicist, chose a ridge where moist air blew across the site. She rejected a sheltered valley, even though it was closer to the school. The system used no pump. Instead, gravity carried the water downhill.",
    "Omar, the technician, stretched two types of mesh between posts. Tiny droplets formed on the fibres, joined together and fell into a gutter. From there a pipe carried the liquid to a covered tank. A filter removed sand before the water reached the tank. A valve at the base allowed gardeners to fill buckets.",
    "In May the cotton mesh collected 18 litres a day and the nylon mesh collected 24. In June the figures were 12 and 16 respectively. Cotton panels were easier to repair. Both materials performed poorly on still days, even when the fog was thick.",
    "Patel, the school nurse, arranged laboratory tests. Salt levels were low, but bacteria appeared in two samples. She advised using the supply only in the garden until treatment was available. Lin suggested fitting a wind sensor to explain daily changes in output. Omar offered to train pupils to replace damaged panels."
], [
    ("Matching Features","Who rejected the valley?",PEOPLE,"Lin","She rejected a sheltered valley","She chỉ Lin ở câu trước."),
    ("Matching Features","Who organised checks on water quality?",PEOPLE,"Patel","arranged laboratory tests","Organised checks tương ứng arranged tests."),
    ("Matching Features","Who proposed teaching maintenance skills?",PEOPLE,"Omar","train pupils to replace damaged panels","Thay tấm hỏng là bảo trì."),
    ("Matching Sentence Endings","Complete the sentence. The cotton panels …",ENDS,ENDS[0],"Cotton panels were easier to repair","Phân biệt khả năng sửa chữa và lượng nước thu được."),
    ("Summary Completion","ONE WORD. The site was on a ____ exposed to moist air.",[],"ridge","chose a ridge","Địa điểm được chọn là sống núi."),
    ("Summary Completion","ONE WORD. Instead of a pump, the system relied on ____.",[],"gravity","gravity carried the water downhill","Relied on hỏi lực vận chuyển nước."),
    ("Table Completion","Write a number. May | nylon | ____ litres per day.",[],"24","nylon mesh collected 24","Chọn đúng tháng và vật liệu."),
    ("Table Completion","Write a number. June | cotton | ____ litres per day.",[],"12","In June the figures were 12 and 16 respectively","Respectively giữ thứ tự cotton rồi nylon."),
    ("Flow-chart Completion","ONE WORD. Droplets join → fall into a ____ → enter a pipe.",[],"gutter","fell into a gutter","Máng hứng nằm trước ống."),
    ("Diagram Labelling","ONE WORD. Label X in the diagram below the passage.",[],"filter","A filter removed sand","X nằm trước bể và loại cát."),
    ("Diagram Labelling","ONE WORD. Label Y at the bottom of the tank.",[],"valve","A valve at the base","Base nghĩa là đáy."),
    ("Note Completion","ONE WORD. Safety concern in two samples: ____.",[],"bacteria","bacteria appeared in two samples","Muối thấp, vi khuẩn mới là vấn đề."),
])
WATER["payload"]["diagram"] = "Mesh → gutter → pipe → [X: removes sand]\n                               ↓\n                             Tank\n                               ↓\n                         [Y: outlet] → bucket"


def listening(key, title, part, turns, rows, diagram=""):
    questions = []
    for number, (kind, prompt, options, answer, turn, explanation) in enumerate(rows, 1):
        questions.append(dict(id=str(number), qtype=kind, question=prompt, options=options,
                              correct_answer=answer, replay_turn=turn,
                              paraphrase_note_vi=explanation))
    return dict(seed_key=key, skill="listening", subtype=part,
                payload=dict(title=title, part=part, level="Level 1",
                             level_label=f"Luyện dạng bài · {len(rows)} câu", diagram=diagram,
                             context_vi="Đọc yêu cầu trước khi nghe. Sau khi nộp, nghe lại từng đoạn và đối chiếu lời thoại.",
                             dialogue=[dict(speaker=s, text=t) for s,t in turns],
                             questions=questions, key_vocab=[]))


MAP = listening("skills-map","Riverside campus · Map and plan","Part 2",[
    ("Guide","Welcome to Riverside. North is at the top of your map. Start at the south gate, facing north. The first building on your left is our new clinic. The old clinic was across the path, but that building now houses the bookshop."),
    ("Guide","Walk straight up to the fountain. Turn right and follow the path to the end. The building there is the theatre. Directly opposite it, on the other side of the fountain, is the café."),
    ("Guide","Return to the fountain and head north. Just before the river, the building on your right is the studio. The one to the west is reserved for staff."),
    ("Guide","Inside the studio, the lockers are beside the entrance. Please leave your bags there. The room at the far end is for printing, although it used to be a kitchen.")
],[
    ("Map Labelling","New clinic",list("ABCDEF"),"E",0,"Từ cổng phía nam nhìn lên, bên trái là phía tây."),
    ("Map Labelling","Bookshop",list("ABCDEF"),"F",0,"Hiệu sách ở vị trí phòng khám cũ."),
    ("Map Labelling","Theatre",list("ABCDEF"),"D",1,"Rẽ phải khi đi về phía bắc là đi về phía đông."),
    ("Map Labelling","Café",list("ABCDEF"),"C",1,"Quán nằm đối diện nhà hát qua đài phun nước."),
    ("Map Labelling","Studio",list("ABCDEF"),"B",2,"Bên phải khi đi về phía sông là ô đông bắc."),
    ("Plan Labelling","Studio plan. What is at X? ONE WORD.",[],"lockers",3,"Beside the entrance chỉ vị trí ngay cửa."),
    ("Plan Labelling","Studio plan. Activity in Y? ONE WORD.",[],"printing",3,"Used to be mô tả công dụng cũ.")
],"""              N ↑
             River
       [A]    │    [B]
              │
       [C] ── ⛲ ── [D]
              │
       [E]    │    [F]
          South gate

Studio · inside
┌──────────────┐
│      Y       │
├──────  ──────┤
│ X            │
└─── Entry ────┘""")

ROLES = ["interviews","photographs","budget","transport"]
PROJECT = listening("skills-project","Field research · Matching and multiple answers","Part 3",[
    ("Maya","I was going to take the photographs, but my camera is broken. Could you do that, Ben? I'll speak to the residents instead."),
    ("Ben","Of course. Rosa has already booked the minibus, so transport is sorted. Our tutor will look after the budget."),
    ("Maya","For the report, we must include a map and a short abstract. A video is optional and the tutor specifically asked us to leave out the raw recordings."),
    ("Ben","Let's test the questions on Friday. No, the hall is closed then. Saturday works. We can meet in the library at nine."),
    ("Maya","After the interviews, remove all names, then group the responses by theme. Finally, send a copy to the council.")
],[
    ("Matching","Maya is responsible for …",ROLES,"interviews",0,"Speak to residents diễn đạt lại interviews."),
    ("Matching","Ben is responsible for …",ROLES,"photographs",1,"Ben đồng ý với đề nghị chụp ảnh của Maya ở lượt trước."),
    ("Matching","Rosa is responsible for …",ROLES,"transport",1,"Booked the minibus nghĩa là lo phương tiện."),
    ("Multiple Answer","Which TWO items are compulsory? Select two.",["video","map","raw recordings","abstract"],"map | abstract",2,"Must include chỉ yêu cầu bắt buộc. Optional là tùy chọn."),
    ("Note Completion","Trial day (ONE WORD): ____",[],"Saturday",3,"Friday bị hủy vì hội trường đóng cửa."),
    ("Table Completion","Trial | meeting place | ____ (ONE WORD)",[],"library",3,"Hall là địa điểm đóng cửa."),
    ("Flow-chart Completion","Remove names → group responses by ____ → send copy. ONE WORD.",[],"theme",4,"By theme nghĩa là theo chủ đề."),
    ("Short Answer","Who receives a copy? ONE WORD.",[],"council",4,"Người nhận xuất hiện sau send a copy to the.")
])


def task(key, title, data, tips, words):
    return dict(seed_key=key, skill="writing", subtype="Task 1 Academic", payload=dict(
        title="Task 1 Academic — "+title, task_type="Task 1", min_words=150, time_minutes=20,
        prompt=data+"\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant. Write at least 150 words.",
        outline_tips_vi=tips, useful_vocab=words))


WRITING = [
    task("skills-town","Map · Harbour Road, 2000 and 2025",
         "The plans show Harbour Road in two years. North is at the top. Each row runs west to east.\n\n2000\n| West | Centre | East |\n|---|---|---|\n| Woods | School | Farmland |\n| Road | Road | Road |\n| Car park | Market | Pier |\n\n2025\n| West | Centre | East |\n|---|---|---|\n| Park | School | Flats |\n| Cycle lane and road | Cycle lane and road | Cycle lane and road |\n| Bus station | Market | Extended pier |",
         ["Tổng quan về nhà ở và giao thông, nêu cả địa điểm giữ nguyên.","Chia thân bài theo hai phía con đường. Dùng quá khứ đơn cho cả hai mốc."],
         ["was converted into","remained unchanged","to the east of"]),
    task("skills-paper","Process · Recycling office paper",
         "The diagram shows how used office paper is recycled.\nCollection bins → sorting by colour → shredding → mixing with warm water → screening (staples and plastic removed) → ink removal using air bubbles → pressing into sheets → drying on heated rollers → cutting and packing → delivery to offices.",
         ["Nêu điểm đầu và cuối. Gom các bước thành chuẩn bị, làm sạch và tạo giấy mới.","Dùng hiện tại đơn bị động khi tác nhân không quan trọng. Tránh tự thêm thời lượng."],
         ["is shredded","is screened","once the ink has been removed"]),
    task("skills-travel","Mixed charts · Commuting time and transport",
         "The bar data show average one-way commuting time in minutes. The table shows the share of commuters by main mode in the same town.\n\n| Year | 2010 | 2015 | 2020 |\n|---|---|---|---|\n| Minutes | 36 | 34 | 29 |\n\n| Mode | 2010 | 2020 |\n|---|---|---|\n| Car | 60% | 42% |\n| Bus | 25% | 30% |\n| Bicycle | 10% | 21% |\n| Walking | 5% | 7% |",
         ["Overview cần bao quát cả thời gian và cơ cấu phương tiện.","Tỷ lệ đi ô tô giảm 18 điểm phần trăm. Hai xu hướng đồng thời chưa chứng minh quan hệ nhân quả."],
         ["fell by seven minutes","percentage points","more than doubled"])
]
EXTRA_ITEMS = [LIBRARY, WATER, MAP, PROJECT, *WRITING]
