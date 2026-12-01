"""8 deep Bento-style Grammar & Sentence Structure lessons for IELTS 5.0 - 5.5 (72 tiered exercises)."""

from __future__ import annotations

from typing import Any


def _q(tier: str, q: str, options: list[str], correct: str, explain_vi: str) -> dict[str, Any]:
    return {"tier": tier, "q": q, "options": options, "correct": correct, "explain_vi": explain_vi}


GRAMMAR_LESSONS: list[dict[str, Any]] = [
    {
        "id": "gr-01",
        "code": "01",
        "title": "3 Loại câu cốt lõi (Câu đơn, Câu ghép, Câu phức)",
        "short_title": "3 Loại câu & Nối câu",
        "level": "Band 5.0–5.5",
        "goal_vi": "Viết câu đúng chuẩn, chấm dứt hoàn toàn lỗi ghép 2 câu bằng dấu phẩy (Comma Splice).",
        "opening_example": {
            "en": "City life is convenient, but the cost of living is high.",
            "vi": "Cuộc sống thành thị rất tiện lợi, nhưng chi phí sinh hoạt lại cao.",
            "note_vi": "Hai vế độc lập được nối sạch sẽ bằng ', but' thay vì chỉ dùng dấu phẩy.",
        },
        "summary_vi": (
            "Để chắc mốc IELTS 5.0–5.5, bạn KHÔNG cần câu dài ngoằng khó hiểu — chỉ cần kiểm soát chuẩn 3 loại câu: "
            "Câu đơn (Simple), Câu ghép (Compound với and/but/so), và Câu phức (Complex với because/although/when/which)."
        ),
        "main_structure": {
            "title": "Nguyên tắc vàng khi nối 2 mệnh đề",
            "pattern": "Clause 1, + and / but / so + Clause 2\nAlthough / Because + Clause 1, + Clause 2\nClause 1. However, + Clause 2",
            "note_vi": "1 câu chỉ có 1 động từ chính trừ khi có từ nối hoặc mệnh đề quan hệ.",
        },
        "step_analysis": [
            {"step": "01", "title": "Đếm số cặp Chủ ngữ – Động từ", "desc": "Nếu trong câu có 2 cặp S–V độc lập, bạn BẮT BUỘC phải có dấu chấm (.) hoặc từ nối."},
            {"step": "02", "title": "Chọn đúng 1 từ nối (không dùng kép)", "desc": "Đã dùng 'Although' thì bỏ 'but'. Đã dùng 'Because' thì bỏ 'so'."},
            {"step": "03", "title": "Kiểm tra dấu câu trước 'However'", "desc": "'However' không phải liên từ nối câu — luôn đặt dấu chấm (.) hoặc chấm phẩy (;) trước nó."},
        ],
        "formulas": [
            {"label": "Câu đơn (Simple)", "pattern": "S + V + (O)", "example": "Many young people enjoy online shopping.", "vi": "Nhiều người trẻ thích mua sắm trực tuyến.", "note_vi": "Gọn, rõ ý, ít sai ngữ pháp."},
            {"label": "Câu ghép (Compound)", "pattern": "Clause 1, and / but / so + Clause 2", "example": "The bus is cheap, so many students use it every day.", "vi": "Xe buýt rẻ nên nhiều sinh viên dùng nó mỗi ngày.", "note_vi": "Luôn có dấu phẩy + FANBOYS (and, but, so, or)."},
            {"label": "Câu phức (Complex)", "pattern": "Although / Because / When + S + V, S + V", "example": "Although my job is stressful, I still study English daily.", "vi": "Dù công việc áp lực, tôi vẫn học tiếng Anh mỗi ngày.", "note_vi": "Chỉ dùng 1 từ nối duy nhất."},
            {"label": "Chuyển ý với However", "pattern": "Clause 1. However, Clause 2", "example": "Studying online saves time. However, it requires self-discipline.", "vi": "Học online tiết kiệm thời gian. Tuy nhiên, nó đòi hỏi tính tự giác.", "note_vi": "Sau 'However' luôn có dấu phẩy."},
        ],
        "common_mistakes": [
            {"wrong": "Students use phones too much, it harms their sleep.", "right": "Students use phones too much, which harms their sleep.", "why_vi": "Lỗi Comma Splice — không nối 2 mệnh đề độc lập chỉ bằng dấu phẩy."},
            {"wrong": "Although the exam was hard, but I passed.", "right": "Although the exam was hard, I passed.", "why_vi": "Tiếng Việt nói 'Mặc dù... nhưng...', tiếng Anh chỉ chọn 1 trong 2."},
            {"wrong": "Because traffic was heavy, so I arrived late.", "right": "Because traffic was heavy, I arrived late.", "why_vi": "Không dùng song song 'Because' và 'so'."},
        ],
        "checklist_vi": [
            "Mình đã kiểm tra xem có ghép 2 câu chỉ bằng dấu phẩy không?",
            "Mình có lỡ viết 'Although ... but' hoặc 'Because ... so' không?",
            "Trước từ 'However' mình đã dùng dấu chấm (.) hoặc chấm phẩy (;) chưa?",
        ],
        "quiz": [
            _q("easy", "Chọn câu ghép ĐÚNG ngữ pháp:", ["A. Fast food is cheap, it is unhealthy.", "B. Fast food is cheap, but it is unhealthy.", "C. Fast food is cheap, however, it is unhealthy."], "B. Fast food is cheap, but it is unhealthy.", "Câu ghép chuẩn nối bằng ', but'."),
            _q("easy", "Chọn câu phức ĐÚNG ngữ pháp:", ["A. Because it rained, so we stayed home.", "B. Because it rained, we stayed home.", "C. It rained, we stayed home."], "B. Because it rained, we stayed home.", "Không dùng 'so' khi đã có 'Because'."),
            _q("easy", "Điền từ nối phù hợp: 'I was tired, _____ I went to bed early.'", ["A. although", "B. because", "C. so", "D. however"], "C. so", "Chỉ kết quả sau dấu phẩy → 'so'."),
            _q("medium", "Chọn câu viết ĐÚNG dấu câu với 'however':", ["A. Remote work is flexible, however, it can feel lonely.", "B. Remote work is flexible. However, it can feel lonely.", "C. Although remote work is flexible. However, it is lonely."], "B. Remote work is flexible. However, it can feel lonely.", "Trước 'However' bắt buộc là dấu chấm hoặc chấm phẩy."),
            _q("medium", "Câu nào KHÔNG mắc lỗi Comma Splice?", ["A. Many people drive cars, traffic gets worse.", "B. Many people drive cars, so traffic gets worse.", "C. Many people drive cars, therefore traffic gets worse."], "B. Many people drive cars, so traffic gets worse.", "'so' là liên từ nối 2 mệnh đề độc lập hợp lệ."),
            _q("medium", "Sửa câu sau: 'Although she studied hard, but she failed.'", ["A. Bỏ 'Although' hoặc bỏ 'but'", "B. Đổi 'hard' thành 'hardly'", "C. Đổi 'failed' thành 'fail'"], "A. Bỏ 'Although' hoặc bỏ 'but'", "Chỉ dùng 1 liên từ nhượng bộ trong 1 câu."),
            _q("hard", "Cách nâng cấp hay nhất cho câu lỗi: 'Students spend hours on TikTok, it reduces their focus.'", ["A. Students spend hours on TikTok, that reduces their focus.", "B. Students spend hours on TikTok, which reduces their focus.", "C. Students spend hours on TikTok, reducing it their focus."], "B. Students spend hours on TikTok, which reduces their focus.", "', which + V' thay cho cả mệnh đề trước — rất ăn điểm Writing."),
            _q("hard", "Chọn câu đúng dấu câu nhất:", ["A. Public buses are affordable; however, they are often crowded.", "B. Public buses are affordable, however, they are often crowded.", "C. Although public buses are affordable; however, they are crowded."], "A. Public buses are affordable; however, they are often crowded.", "Dùng '; however,' nối 2 mệnh đề tương phản cực gọn."),
            _q("hard", "Câu nào sau đây là MỘT câu hoàn chỉnh (không bị cụt)?", ["A. Because many people live in cities.", "B. Although the weather was cold and rainy all week.", "C. Although the weather was cold, we still enjoyed our trip."], "C. Although the weather was cold, we still enjoyed our trip.", "Câu A & B chỉ có mệnh đề phụ (fragment), thiếu mệnh đề chính."),
        ],
    },
    {
        "id": "gr-02",
        "code": "02",
        "title": "5 Thì dùng 90% trong IELTS 5.0–5.5",
        "short_title": "5 Thì cốt lõi IELTS",
        "level": "Band 5.0–5.5",
        "goal_vi": "Dùng chuẩn xác 5 thì thiết yếu nhất cho cả Speaking và Writing mà không bị loạn 12 thì.",
        "opening_example": {
            "en": "Online shopping has grown rapidly since 2015, and more people are using mobile apps nowadays.",
            "vi": "Mua sắm trực tuyến đã tăng nhanh từ năm 2015, và ngày nay ngày càng nhiều người dùng ứng dụng di động.",
            "note_vi": "Kết hợp Hiện tại hoàn thành ('since 2015') + Hiện tại tiếp diễn ('nowadays').",
        },
        "summary_vi": (
            "Trong phòng thi IELTS 5.0–5.5, 90% câu bạn nói và viết chỉ xoay quanh 5 thì: "
            "Hiện tại đơn (thói quen/quan điểm), Hiện tại tiếp diễn (xu hướng hiện nay), Quá khứ đơn (chuyện đã xong / năm cũ), "
            "Hiện tại hoàn thành (từ quá khứ đến nay), và Tương lai (will / be going to)."
        ),
        "main_structure": {
            "title": "Bản đồ chọn thì nhanh theo dấu hiệu thời gian",
            "pattern": "usually / always / every day  →  Hiện tại đơn (V / V-s)\nnowadays / currently / today  →  Hiện tại tiếp diễn (am/is/are + V-ing)\nyesterday / last year / in 2010 / ago  →  Quá khứ đơn (V2/V-ed)\nsince / for / recently / over the past decade  →  Hiện tại hoàn thành (have/has + V3)",
            "note_vi": "Chỉ cần nhìn từ khóa thời gian là chọn đúng thì 95% trường hợp.",
        },
        "step_analysis": [
            {"step": "01", "title": "Xác định mốc thời gian đã đóng hay còn mở", "desc": "'in 2020' hoặc 'two years ago' là đã đóng → Quá khứ đơn. 'since 2020' vẫn đang tiếp diễn → Hiện tại hoàn thành."},
            {"step": "02", "title": "Tả biểu đồ Task 1: soi trục năm trước", "desc": "Năm 2005–2020 → chia Quá khứ đơn toàn bài. Năm 2035 → dùng 'is predicted to / will'."},
            {"step": "03", "title": "Speaking Part 2 kể chuyện quá khứ", "desc": "Nhớ lùi động từ sang Quá khứ đơn (went, saw, felt, bought) xuyên suốt câu chuyện."},
        ],
        "formulas": [
            {"label": "Hiện tại đơn", "pattern": "S + V(s/es) / am-is-are", "example": "Many office workers drink coffee every morning.", "vi": "Nhiều nhân viên văn phòng uống cà phê mỗi sáng.", "note_vi": "Chủ ngữ số ít thêm s/es."},
            {"label": "Hiện tại tiếp diễn", "pattern": "S + am/is/are + V-ing", "example": "More young people are working remotely nowadays.", "vi": "Ngày nay ngày càng nhiều người trẻ làm việc từ xa.", "note_vi": "Rất tự nhiên để mở bài Writing Task 2."},
            {"label": "Quá khứ đơn", "pattern": "S + V2/V-ed", "example": "In 2010, cinema visits reached 62%.", "vi": "Năm 2010, lượt đi xem phim đạt 62%.", "note_vi": "Dùng cho mọi mốc thời gian đã chấm dứt."},
            {"label": "Hiện tại hoàn thành", "pattern": "S + have/has + V3/V-ed", "example": "The city has built three new bridges since 2018.", "vi": "Thành phố đã xây 3 cây cầu mới từ năm 2018.", "note_vi": "Kết nối quá khứ với kết quả ở hiện tại."},
        ],
        "common_mistakes": [
            {"wrong": "I have visited Da Nang two years ago.", "right": "I visited Da Nang two years ago.", "why_vi": "Có mốc thời gian cụ thể đã qua ('two years ago') bắt buộc dùng Quá khứ đơn."},
            {"wrong": "I live in Ho Chi Minh City since 2021.", "right": "I have lived in Ho Chi Minh City since 2021.", "why_vi": "Có 'since 2021' phải dùng Hiện tại hoàn thành."},
            {"wrong": "Technology help people communicate faster.", "right": "Technology helps people communicate faster.", "why_vi": "'Technology' là danh từ không đếm được (số ít) → 'helps'."},
        ],
        "checklist_vi": [
            "Có từ 'ago / yesterday / in 2015' mình đã dùng Quá khứ đơn chưa?",
            "Có từ 'since / for / over the last 10 years' mình đã dùng Hiện tại hoàn thành chưa?",
            "Trong Speaking Part 2 kể chuyện cũ, mình có quên chia động từ quá khứ không?",
        ],
        "quiz": [
            _q("easy", "Every weekend, I _____ football with my colleagues.", ["A. play", "B. played", "C. am playing", "D. have played"], "A. play", "Thói quen lặp lại ('Every weekend') → Hiện tại đơn."),
            _q("easy", "Yesterday evening, we _____ dinner at a small noodle shop.", ["A. have", "B. had", "C. have had", "D. are having"], "B. had", "'Yesterday evening' → Quá khứ đơn ('had')."),
            _q("easy", "Look! The bus _____ right now.", ["A. comes", "B. came", "C. is coming", "D. has come"], "C. is coming", "Đang diễn ra lúc nói ('right now') → Hiện tại tiếp diễn."),
            _q("medium", "The number of electric cars _____ sharply since 2020.", ["A. rose", "B. rises", "C. has risen", "D. is rise"], "C. has risen", "'since 2020' → Hiện tại hoàn thành ('has risen')."),
            _q("medium", "Between 2005 and 2015, coal usage _____ from 41% to 15%.", ["A. falls", "B. fell", "C. has fallen", "D. is falling"], "B. fell", "Khoảng thời gian đã kết thúc hoàn toàn (2005–2015) → Quá khứ đơn."),
            _q("medium", "Nowadays, an increasing number of students _____ English online.", ["A. studied", "B. are studying", "C. has studied", "D. will studied"], "B. are studying", "Xu hướng hiện tại ('Nowadays') → Hiện tại tiếp diễn."),
            _q("hard", "Chọn câu ĐÚNG thì:", ["A. I have graduated from university in 2022.", "B. I graduated from university in 2022.", "C. I graduate from university in 2022."], "B. I graduated from university in 2022.", "Có năm 'in 2022' đã qua → Quá khứ đơn."),
            _q("hard", "Over the last decade, remote work _____ how companies hire staff.", ["A. changed", "B. changes", "C. has changed", "D. was changing"], "C. has changed", "'Over the last decade' tính đến hiện tại → Hiện tại hoàn thành."),
            _q("hard", "When I arrived at the station, the train _____ already left.", ["A. has", "B. had", "C. was", "D. is"], "B. had", "Xảy ra TRƯỚC 1 hành động quá khứ ('arrived') → Quá khứ hoàn thành ('had left')."),
        ],
    },
    {
        "id": "gr-03",
        "code": "03",
        "title": "Hòa hợp Chủ ngữ – Động từ (Tránh mất điểm oan)",
        "short_title": "Hòa hợp Chủ – Vị",
        "level": "Band 5.0–5.5",
        "goal_vi": "Chia chuẩn động từ số ít/nhiều trong cụm chủ ngữ dài — vá triệt để lỗi câu 15 bạn vừa gặp.",
        "opening_example": {
            "en": "The number of tourists visiting coastal cities has increased dramatically.",
            "vi": "Số lượng du khách đến thăm các thành phố ven biển đã tăng mạnh.",
            "note_vi": "Chủ ngữ chính là 'The number' (số ít), KHÔNG phải 'cities' → chia 'has'.",
        },
        "summary_vi": (
            "Hầu hết lỗi chia sai động từ không phải do không biết quy tắc, mà do bị đánh lừa bởi danh từ đứng ngay trước động từ! "
            "Hãy khoanh tròn DANH TỪ LÕI ở đầu chủ ngữ trước khi chia động từ."
        ),
        "main_structure": {
            "title": "4 cấu trúc Chủ ngữ bẫy kinh điển",
            "pattern": "The number of + N(số nhiều)  →  V(SỐ ÍT: is / has)\nA number of + N(số nhiều)    →  V(SỐ NHIỀU: are / have)\nOne of the + adj-est + N(số nhiều)  →  V(SỐ ÍT)\nV-ing + ... (làm chủ ngữ)   →  V(SỐ ÍT)",
            "note_vi": "Mẹo nhớ: 'The number' = Con số (1 con số → số ít). 'A number of' = Nhiều (→ số nhiều).",
        },
        "step_analysis": [
            {"step": "01", "title": "Bỏ qua cụm giới từ (of / in / visiting...)", "desc": "Trong 'The price of houses in big cities is rising', danh từ lõi là 'The price' → 'is'."},
            {"step": "02", "title": "Nhớ bộ đôi Everyone / Someone / Each", "desc": "Tuy nghĩa là mọi người nhưng ngữ pháp luôn là SỐ ÍT ('Everyone wants...')."},
            {"step": "03", "title": "Kiểm tra danh từ không đếm được", "desc": "information, advice, equipment, knowledge, traffic, homework → KHÔNG thêm 's' và chia số ít."},
        ],
        "formulas": [
            {"label": "The number of", "pattern": "The number of + N(pl) + V(singular)", "example": "The number of online learners has doubled.", "vi": "Số lượng người học online đã tăng gấp đôi.", "note_vi": "Cực hay dùng trong Writing Task 1 & 2."},
            {"label": "One of the + N(pl)", "pattern": "One of the + N(số nhiều) + is/was", "example": "One of the biggest advantages is saving time.", "vi": "Một trong những lợi ích lớn nhất là tiết kiệm thời gian.", "note_vi": "N phía sau bắt buộc thêm 's' (advantages), động từ chia 'is'."},
            {"label": "V-ing làm chủ ngữ", "pattern": "V-ing + (O) + V(singular)", "example": "Doing regular exercise improves your mood.", "vi": "Tập thể dục đều đặn cải thiện tâm trạng của bạn.", "note_vi": "Không dùng V nguyên mẫu ('Do regular exercise is...' ❌)."},
            {"label": "Danh từ không đếm được", "pattern": "Much / A lot of + uncountable N + is", "example": "This website offers a lot of useful information.", "vi": "Trang web này cung cấp rất nhiều thông tin hữu ích.", "note_vi": "Không viết 'informations' hay 'advices'."},
        ],
        "common_mistakes": [
            {"wrong": "The number of cars on the road are growing.", "right": "The number of cars on the road is growing.", "why_vi": "Chủ ngữ chính là 'The number' → 'is'."},
            {"wrong": "One of the main problem is air pollution.", "right": "One of the main problems is air pollution.", "why_vi": "Một trong những vấn đề → 'problems' phải ở số nhiều."},
            {"wrong": "Everyone in my office want flexible hours.", "right": "Everyone in my office wants flexible hours.", "why_vi": "'Everyone' luôn đi với động từ số ít → 'wants'."},
        ],
        "checklist_vi": [
            "Gặp 'The number of' mình đã chia động từ số ít chưa?",
            "Gặp 'One of the' mình đã thêm 's' cho danh từ và chia động từ số ít chưa?",
            "Khi lấy hành động làm đầu câu, mình đã thêm '-ing' chưa?",
        ],
        "quiz": [
            _q("easy", "Everyone in my class _____ to get Band 5.5 or higher.", ["A. want", "B. wants", "C. wanting", "D. are wanting"], "B. wants", "'Everyone' luôn chia động từ số ít."),
            _q("easy", "The internet provides a lot of useful _____.", ["A. informations", "B. information", "C. an information", "D. many information"], "B. information", "'information' là danh từ không đếm được."),
            _q("easy", "_____ English podcasts every morning helps improve listening.", ["A. Listen to", "B. Listening to", "C. Listens to", "D. Listened to"], "B. Listening to", "Hành động làm chủ ngữ dùng V-ing."),
            _q("medium", "The number of tourists visiting Da Nang _____ increased rapidly.", ["A. have", "B. has", "C. are", "D. were"], "B. has", "'The number of...' + V số ít ('has')."),
            _q("medium", "A number of employees _____ already switched to remote work.", ["A. has", "B. have", "C. is", "D. was"], "B. have", "'A number of' (= nhiều) + V số nhiều ('have')."),
            _q("medium", "One of the biggest _____ of living in the countryside is fresh air.", ["A. benefit", "B. benefits", "C. benefiting", "D. beneficial"], "B. benefits", "'One of the + danh từ số nhiều' → 'benefits'."),
            _q("hard", "The quality of public services in these small towns _____ improved recently.", ["A. have", "B. has", "C. are", "D. were"], "B. has", "Danh từ lõi là 'The quality' (số ít), bỏ qua cụm 'of public services in these small towns'."),
            _q("hard", "Each of the students in the group _____ responsible for one slide.", ["A. are", "B. were", "C. is", "D. have"], "C. is", "'Each of + N số nhiều' luôn chia động từ số ít ('is')."),
            _q("hard", "Chọn câu ĐÚNG hoàn toàn:", ["A. Learning new skills and meeting people is fun.", "B. The number of people who buys e-bikes has grown.", "C. One of the reasons why traffic is bad is poor public transport."], "C. One of the reasons why traffic is bad is poor public transport.", "'One of the reasons' (số nhiều) + động từ chính 'is' (số ít) — chuẩn tuyệt đối!"),
        ],
    },
    {
        "id": "gr-04",
        "code": "04",
        "title": "Cấu trúc Động từ (Verb Patterns) hay sai nhất",
        "short_title": "Verb Patterns (V-ing / to V)",
        "level": "Band 5.0–5.5",
        "goal_vi": "Dùng chuẩn suggest, spend time, make/let, used to vs be used to — vá trực tiếp lỗi câu 16.",
        "opening_example": {
            "en": "I suggest practising listening for 20 minutes a day instead of cramming before the exam.",
            "vi": "Mình gợi ý luyện nghe 20 phút mỗi ngày thay vì học nhồi trước kỳ thi.",
            "note_vi": "Sau 'suggest' dùng V-ing (hoặc 'suggest that + S + V'), KHÔNG dùng 'suggest you to...'.",
        },
        "summary_vi": (
            "Lỗi sai dạng động từ xuất phát từ thói quen dịch từng chữ tiếng Việt sang tiếng Anh. "
            "Chỉ cần thuộc 5 mẫu động từ tần suất cao nhất dưới đây, câu viết và nói của bạn sẽ tự nhiên hơn hẳn."
        ),
        "main_structure": {
            "title": "5 nhóm Verb Patterns vàng",
            "pattern": "enjoy / avoid / mind / finish / spend time  +  V-ing\nsuggest  +  V-ing  |  suggest (that) S + V(nguyên mẫu)\nwant / decide / plan / choose / need / agree  +  to V\nmake / let + O  +  V(nguyên mẫu — không 'to')\nused to + V (đã từng)  ≠  be/get used to + V-ing (đã quen với)",
            "note_vi": "Đặc biệt nhớ: 'agree' là động từ thường ('I agree', KHÔNG viết 'I am agree').",
        },
        "step_analysis": [
            {"step": "01", "title": "Gặp 'suggest' → tuyệt đối cấm 'to V'", "desc": "Chọn 1 trong 2: 'suggest + V-ing' hoặc 'suggest (that) you + V nguyên mẫu'."},
            {"step": "02", "title": "Gặp 'spend time/money' → luôn là V-ing", "desc": "'spend two hours studying / watching / commuting'."},
            {"step": "03", "title": "Soi xem có 'be/get' trước 'used to' không", "desc": "Không có 'be' → 'used to live' (đã từng). Có 'be/get' → 'am used to waking up early' (đã quen)."},
        ],
        "formulas": [
            {"label": "Suggest chuẩn", "pattern": "suggest + V-ing / suggest (that) S + V", "example": "I suggest that you practise speaking every day.", "vi": "Tôi gợi ý bạn nên luyện nói mỗi ngày.", "note_vi": "Lỗi phổ biến nhất trong bài test của bạn — nhớ kỹ mẫu này!"},
            {"label": "Spend time + V-ing", "pattern": "spend + time/money + V-ing", "example": "Many teenagers spend hours watching short videos.", "vi": "Nhiều thanh thiếu niên dành hàng giờ xem video ngắn.", "note_vi": "Rất hay dùng trong chủ đề Technology & Lifestyle."},
            {"label": "Make / Let + O + V", "pattern": "make / let + O + V(bare)", "example": "Listening to music makes me feel relaxed.", "vi": "Nghe nhạc khiến tôi cảm thấy thư giãn.", "note_vi": "Không thêm 'to' trước 'feel'."},
            {"label": "Be used to + V-ing", "pattern": "be / get used to + N / V-ing", "example": "Now I am completely used to waking up at 6 a.m.", "vi": "Giờ tôi đã hoàn toàn quen với việc dậy lúc 6 giờ sáng.", "note_vi": "Ở đây 'to' là giới từ nên đi với V-ing."},
        ],
        "common_mistakes": [
            {"wrong": "I suggest you to spend more time practising.", "right": "I suggest (that) you spend more time practising.", "why_vi": "Không có cấu trúc 'suggest somebody to do'."},
            {"wrong": "I am agree with this opinion.", "right": "I agree with this opinion.", "why_vi": "'agree' là động từ, không dùng kèm 'am/is/are'."},
            {"wrong": "Working out makes me to feel stronger.", "right": "Working out makes me feel stronger.", "why_vi": "Sau 'make + O' là động từ nguyên mẫu không 'to'."},
        ],
        "checklist_vi": [
            "Mình có bao giờ viết 'suggest someone to V' hay 'I am agree' không?",
            "Sau 'spend time', 'enjoy', 'avoid', mình đã chia V-ing chưa?",
            "Sau 'make me / let me', mình đã bỏ 'to' chưa?",
        ],
        "quiz": [
            _q("easy", "I enjoy _____ to English podcasts on the bus.", ["A. listen", "B. listening", "C. to listen", "D. listened"], "B. listening", "'enjoy + V-ing'."),
            _q("easy", "We decided _____ to a quieter neighbourhood.", ["A. move", "B. moving", "C. to move", "D. moved"], "C. to move", "'decide + to V'."),
            _q("easy", "Chọn câu ĐÚNG:", ["A. I am agree with you.", "B. I agree with you.", "C. I agreeing with you."], "B. I agree with you.", "'agree' là động từ thường, không dùng 'am'."),
            _q("medium", "I suggest _____ more attention to spelling in Listening Part 1.", ["A. pay", "B. to pay", "C. paying", "D. you to pay"], "C. paying", "'suggest + V-ing'."),
            _q("medium", "Office workers often spend over an hour _____ in traffic.", ["A. sit", "B. to sit", "C. sitting", "D. sat"], "C. sitting", "'spend + time + V-ing'."),
            _q("medium", "Good teachers make students _____ confident when speaking.", ["A. feel", "B. to feel", "C. feeling", "D. felt"], "A. feel", "'make + O + V nguyên mẫu'."),
            _q("hard", "She used to _____ in a small town, so she wasn't used to _____ in heavy traffic.", ["A. living / drive", "B. live / driving", "C. live / drive", "D. living / driving"], "B. live / driving", "'used to + V' (đã từng) vs 'be used to + V-ing' (đã quen)."),
            _q("hard", "My tutor suggested that I _____ a short outline before writing.", ["A. to make", "B. making", "C. make", "D. made"], "C. make", "'suggest that + S + V nguyên mẫu'."),
            _q("hard", "We should avoid _____ personal opinions in Writing Task 1.", ["A. include", "B. to include", "C. including", "D. included"], "C. including", "'avoid + V-ing'."),
        ],
    },
    {
        "id": "gr-05",
        "code": "05",
        "title": "Mệnh đề quan hệ (who, which, that, where)",
        "short_title": "Mệnh đề quan hệ",
        "level": "Band 5.0–5.5",
        "goal_vi": "Gộp 2 câu rời rạc thành 1 câu mượt chuẩn IELTS 5.5–6.0 bằng who, which, where.",
        "opening_example": {
            "en": "Remote work reduces commuting time, which improves employees' work-life balance.",
            "vi": "Làm việc từ xa giảm thời gian đi lại, điều này cải thiện sự cân bằng công việc – cuộc sống của nhân viên.",
            "note_vi": "Cấu trúc ', which + V số ít' là cách nâng câu đơn giản mà hiệu quả nhất trong IELTS!",
        },
        "summary_vi": (
            "Muốn vượt mốc 5.0 dễ dàng, mỗi đoạn Writing hoặc câu trả lời Speaking chỉ cần thêm 1–2 mệnh đề quan hệ "
            "dùng 'who' (người), 'which' (vật hoặc cả vế câu), 'where' (nơi chốn)."
        ),
        "main_structure": {
            "title": "4 đại từ quan hệ đủ dùng cho 5.0–6.0",
            "pattern": "Người + who + V...\nVật + which / that + V...\nCả mệnh đề, + which + V(số ít)...\nNơi chốn + where + S + V...",
            "note_vi": "Quy tắc bất di bất dịch: KHÔNG BAO GIỜ dùng 'that' ngay sau dấu phẩy (,).",
        },
        "step_analysis": [
            {"step": "01", "title": "Nhìn danh từ đứng trước là Người, Vật hay Nơi chốn", "desc": "Người → who. Vật → which/that. Nơi chốn (có S + V theo sau) → where."},
            {"step": "02", "title": "Thay 'It' ở câu thứ 2 bằng ', which'", "desc": "'He works 12 hours a day. It causes burnout.' → 'He works 12 hours a day, which causes burnout.'"},
            {"step": "03", "title": "Chia động từ sau ', which' ở SỐ ÍT", "desc": "Vì 'which' đại diện cho cả sự việc phía trước → luôn thêm s/es (causes, helps, leads to)."},
        ],
        "formulas": [
            {"label": "Chỉ người (who)", "pattern": "Person + who + V...", "example": "Students who read daily expand their vocabulary quickly.", "vi": "Học sinh đọc sách hằng ngày mở rộng vốn từ rất nhanh.", "note_vi": "Dùng 'who' luôn trang trọng và rõ ràng."},
            {"label": "Chỉ vật (which/that)", "pattern": "Thing + which/that + V...", "example": "English is a skill which opens many career doors.", "vi": "Tiếng Anh là kỹ năng mở ra nhiều cánh cửa nghề nghiệp.", "note_vi": "Rất hay dùng để định nghĩa khái niệm."},
            {"label": "Nối cả vế câu (, which)", "pattern": "Clause 1, which + V(số ít)...", "example": "Parks absorb rainwater, which reduces urban flooding.", "vi": "Công viên thấm nước mưa, điều này giảm ngập lụt đô thị.", "note_vi": "Cứu tinh chữa bệnh Comma Splice!"},
            {"label": "Chỉ nơi chốn (where)", "pattern": "Place + where + S + V...", "example": "Da Nang is a coastal city where tourists can enjoy great food.", "vi": "Đà Nẵng là thành phố biển nơi du khách có thể thưởng thức đồ ăn ngon.", "note_vi": "Sau 'where' phải có Chủ ngữ + Động từ."},
        ],
        "common_mistakes": [
            {"wrong": "Traffic is heavy, that wastes a lot of time.", "right": "Traffic is heavy, which wastes a lot of time.", "why_vi": "Cấm dùng 'that' sau dấu phẩy — phải dùng ', which'."},
            {"wrong": "People which live in cities face more stress.", "right": "People who live in cities face more stress.", "why_vi": "Chỉ người dùng 'who', không dùng 'which'."},
        ],
        "checklist_vi": [
            "Sau dấu phẩy mình đã chắc chắn dùng ', which' (không dùng ', that') chưa?",
            "Động từ ngay sau ', which' mình đã chia số ít chưa?",
            "Khi dùng 'where', phía sau đã có đầy đủ Chủ ngữ + Động từ chưa?",
        ],
        "quiz": [
            _q("easy", "A teacher _____ explains clearly makes lessons enjoyable.", ["A. which", "B. who", "C. where", "D. what"], "B. who", "Chỉ người ('A teacher') → 'who'."),
            _q("easy", "This is the café _____ I usually study at weekends.", ["A. who", "B. which", "C. where", "D. whose"], "C. where", "Chỉ nơi chốn + 'I usually study' → 'where'."),
            _q("easy", "I bought a phone _____ has a very strong battery.", ["A. who", "B. where", "C. which", "D. whom"], "C. which", "Chỉ vật ('a phone') → 'which'."),
            _q("medium", "Walking boosts blood flow, _____ helps you think more clearly.", ["A. that", "B. what", "C. which", "D. who"], "C. which", "Thay cho cả mệnh đề sau dấu phẩy → ', which'."),
            _q("medium", "The library _____ opened last month is very modern.", ["A. where", "B. which", "C. who", "D. when"], "B. which", "Bẫy hay gặp: sau chỗ trống là động từ 'opened' (không có chủ ngữ) → phải dùng 'which', KHÔNG dùng 'where'!"),
            _q("medium", "Students _____ parents read to them early often love books.", ["A. who", "B. which", "C. whose", "D. where"], "C. whose", "Sở hữu ('bố mẹ của học sinh') → 'whose'."),
            _q("hard", "Many workers commute for two hours daily, _____ _____ them exhausted.", ["A. that / leave", "B. which / leaves", "C. which / leave", "D. what / leaves"], "B. which / leaves", "', which' đại diện cho cả sự việc (số ít) → 'leaves'."),
            _q("hard", "Chọn câu ĐÚNG ngữ pháp:", ["A. Hanoi, that is the capital of Vietnam, has rich history.", "B. Hanoi, which is the capital of Vietnam, has rich history.", "C. Hanoi, where is the capital of Vietnam, has rich history."], "B. Hanoi, which is the capital of Vietnam, has rich history.", "Mệnh đề quan hệ không xác định (có 2 dấu phẩy) chỉ dùng 'which', không dùng 'that'."),
            _q("hard", "The year _____ I started learning English was 2024.", ["A. where", "B. when", "C. who", "D. what"], "B. when", "Chỉ thời gian ('The year') + S + V → 'when'."),
        ],
    },
    {
        "id": "gr-06",
        "code": "06",
        "title": "Câu bị động & So sánh (Nền tảng Writing Task 1)",
        "short_title": "Bị động & So sánh",
        "level": "Band 5.0–5.5",
        "goal_vi": "Làm chủ 2 cấu trúc quan trọng nhất để viết trọn vẹn Writing Task 1 Academic & General.",
        "opening_example": {
            "en": "In 2020, solar energy was used much more widely than coal.",
            "vi": "Năm 2020, năng lượng mặt trời được sử dụng rộng rãi hơn nhiều so với than đá.",
            "note_vi": "Kết hợp Bị động quá khứ ('was used') + So sánh hơn với trạng từ ('more widely than').",
        },
        "summary_vi": (
            "Để đạt 5.5 ở Writing Task 1, bạn chỉ cần thành thạo: (1) Câu bị động `be + V3`, "
            "(2) So sánh hơn/nhất, và (3) Công thức Động từ + Trạng từ mô tả tăng/giảm (`rose sharply`, `fell steadily`)."
        ),
        "main_structure": {
            "title": "Bộ công thức Writing Task 1 5.5+",
            "pattern": "Bị động:  S + is/are/was/were/has been + V3/V-ed\nSo sánh:  adj-er / more + adj + than  |  the adj-est / the most + adj\nXu hướng: S + rose / increased / fell + slightly / steadily / sharply",
            "note_vi": "Luôn dùng TRẠNG TỪ (-ly) sau động từ, và TÍNH TỪ trước danh từ ('a sharp rise').",
        },
        "step_analysis": [
            {"step": "01", "title": "Kiểm tra chủ ngữ tự làm hay bị làm", "desc": "'Coffee' không tự trồng được → 'Coffee is grown in Vietnam' (Bị động)."},
            {"step": "02", "title": "Phân biệt Động từ + Trạng từ vs Tính từ + Danh từ", "desc": "'sales rose sharply' (V + adv) = 'there was a sharp rise in sales' (adj + N)."},
            {"step": "03", "title": "Tránh lỗi so sánh kép", "desc": "Không viết 'more cheaper' hay 'most highest'."},
        ],
        "formulas": [
            {"label": "Bị động hiện tại / quá khứ", "pattern": "is/are/was/were + V3", "example": "Glass bottles are recycled in a local plant.", "vi": "Chai thủy tinh được tái chế tại nhà máy địa phương.", "note_vi": "Rất cần cho bài Process và bài báo cáo số liệu."},
            {"label": "So sánh hơn", "pattern": "adj-er / more adj + than", "example": "Online sales were higher than store sales in 2025.", "vi": "Doanh số online cao hơn doanh số tại cửa hàng năm 2025.", "note_vi": "Nhớ thêm 'much / far / slightly' để so sánh chính xác hơn."},
            {"label": "So sánh nhất", "pattern": "the + adj-est / most adj", "example": "July had the highest number of museum visitors.", "vi": "Tháng 7 có lượng khách bảo tàng cao nhất.", "note_vi": "Luôn dùng cho câu Overview nêu giá trị cao/thấp nhất."},
            {"label": "Mô tả xu hướng", "pattern": "S + rose / fell + sharply / steadily", "example": "Car commuting fell steadily from 54% to 31%.", "vi": "Việc đi làm bằng ô tô giảm đều từ 54% xuống 31%.", "note_vi": "Cấu trúc dễ nhớ, an toàn tuyệt đối."},
        ],
        "common_mistakes": [
            {"wrong": "Rice is grow in the Mekong Delta.", "right": "Rice is grown in the Mekong Delta.", "why_vi": "Bị động luôn dùng phân từ 2 (V3/V-ed), không dùng V nguyên mẫu."},
            {"wrong": "The figure increased sharp in 2020.", "right": "The figure increased sharply in 2020.", "why_vi": "Bổ nghĩa cho động từ 'increased' cần trạng từ 'sharply'."},
        ],
        "checklist_vi": [
            "Câu bị động đã có đủ cả động từ 'be' (đúng thì) và V3 chưa?",
            "Sau 'rose / increased / fell / dropped' mình đã dùng trạng từ (-ly) chưa?",
            "Mình có quên chữ 'the' trước so sánh nhất không?",
        ],
        "quiz": [
            _q("easy", "English _____ in over fifty countries worldwide.", ["A. speaks", "B. is spoken", "C. is speak", "D. spoken"], "B. is spoken", "Bị động hiện tại đơn: 'is + V3'."),
            _q("easy", "Travelling by bus is _____ than taking a taxi.", ["A. cheap", "B. more cheap", "C. cheaper", "D. cheapest"], "C. cheaper", "'cheap' là tính từ ngắn → 'cheaper than'."),
            _q("easy", "Coal was _____ most popular fuel in 1990.", ["A. a", "B. the", "C. more", "D. much"], "B. the", "So sánh nhất luôn có 'the'."),
            _q("medium", "Between 2015 and 2025, online book sales rose _____ from 45% to 76%.", ["A. sharp", "B. sharply", "C. sharpness", "D. more sharp"], "B. sharply", "Đứng sau động từ 'rose' dùng trạng từ 'sharply'."),
            _q("medium", "There was a _____ decline in coal use between 1990 and 2020.", ["A. dramatically", "B. dramatic", "C. drama", "D. dramatically more"], "B. dramatic", "Đứng trước danh từ 'decline' dùng tính từ 'dramatic'."),
            _q("medium", "The new bridge _____ in 2019 to reduce traffic jams.", ["A. built", "B. was built", "C. is built", "D. has built"], "B. was built", "Bị động quá khứ đơn ('in 2019') → 'was built'."),
            _q("hard", "Over 40% of municipal waste _____ recycled last year.", ["A. were", "B. was", "C. is", "D. has"], "B. was", "'waste' không đếm được (số ít) + 'last year' → 'was recycled'."),
            _q("hard", "E-bikes are _____ more economical to run than petrol cars.", ["A. very", "B. far", "C. too", "D. many"], "B. far", "Nhấn mạnh so sánh hơn dùng 'much / far / a lot' (không dùng 'very more')."),
            _q("hard", "Chọn câu Task 1 ĐÚNG nhất:", ["A. In 2024, Vietnam produced more coffee than Colombia.", "B. In 2024, Vietnam was produced more coffee than Colombia.", "C. In 2024, Vietnam produced most coffee than Colombia."], "A. In 2024, Vietnam produced more coffee than Colombia.", "Vietnam chủ động sản xuất ('produced'), so sánh 2 nước dùng 'more... than'."),
        ],
    },
    {
        "id": "gr-07",
        "code": "07",
        "title": "Câu điều kiện (Loại 1–2–3) & Although vs Despite",
        "short_title": "Điều kiện & Nhượng bộ",
        "level": "Band 5.0–5.5",
        "goal_vi": "Lập luận nguyên nhân–kết quả và tương phản chắc chắn — vá trực tiếp lỗi câu 7 bạn vừa sai.",
        "opening_example": {
            "en": "If governments invest more in buses, traffic congestion will decrease. Despite the initial cost, it benefits everyone.",
            "vi": "Nếu chính phủ đầu tư thêm vào xe buýt, ùn tắc sẽ giảm. Dù tốn chi phí ban đầu, nó mang lại lợi ích cho tất cả mọi người.",
            "note_vi": "Kết hợp Điều kiện loại 1 (đưa giải pháp) + 'Despite + cụm danh từ'.",
        },
        "summary_vi": (
            "Trong Writing Task 2 và Speaking Part 3, Câu điều kiện giúp bạn giải thích hệ quả/giải pháp cực thuyết phục, "
            "còn 'Although / Despite' giúp bạn trình bày 2 mặt vấn đề mà không bị lặp từ 'but'."
        ),
        "main_structure": {
            "title": "Bảng so sánh nhanh 3 loại Điều kiện + Nhượng bộ",
            "pattern": "Loại 1 (Có thật):     If + S + V(hiện tại), S + will/can + V\nLoại 2 (Hiện tại ảo): If + S + V2/were, S + would/could + V\nLoại 3 (Quá khứ ảo):  If + S + had + V3, S + would have + V3\nAlthough + S + V   ≠   Despite + Noun / V-ing",
            "note_vi": "Lỗi hay sai nhất: nhầm vế sau Loại 3 thành 'had' thay vì 'would have + V3'.",
        },
        "step_analysis": [
            {"step": "01", "title": "Không bao giờ đặt 'will' ngay sau 'If'", "desc": "Sai: 'If it will rain...' → Đúng: 'If it rains, we will stay home.'"},
            {"step": "02", "title": "Nhớ cặp Loại 3: 'had V3' ↔ 'would have V3'", "desc": "'If she had checked the timetable, she wouldn't have missed the train.'"},
            {"step": "03", "title": "Kiểm tra có động từ chia thì không khi chọn Although/Despite", "desc": "Có S + V → 'Although'. Chỉ có danh từ hoặc V-ing → 'Despite'."},
        ],
        "formulas": [
            {"label": "Điều kiện loại 1", "pattern": "If + S + V(s/es), S + will + V", "example": "If people recycle more, cities will produce less waste.", "vi": "Nếu mọi người tái chế nhiều hơn, thành phố sẽ thải ít rác hơn.", "note_vi": "Dùng cho đoạn Giải pháp trong Writing Task 2."},
            {"label": "Điều kiện loại 2", "pattern": "If + S + V2/were, S + would + V", "example": "If I had more free time, I would learn to play the guitar.", "vi": "Nếu tôi có thêm thời gian rảnh, tôi sẽ học chơi guitar.", "note_vi": "Dùng rất mượt trong Speaking."},
            {"label": "Điều kiện loại 3", "pattern": "If + S + had V3, S + would have V3", "example": "If he had left earlier, he wouldn't have missed his flight.", "vi": "Nếu anh ấy đi sớm hơn, anh ấy đã không lỡ chuyến bay.", "note_vi": "Vá trực tiếp lỗi câu 7 trong bài test của bạn!"},
            {"label": "Despite + N / V-ing", "pattern": "Despite + Noun / V-ing, S + V", "example": "Despite the heavy rain, the concert went ahead.", "vi": "Bất chấp mưa lớn, buổi hòa nhạc vẫn diễn ra.", "note_vi": "Không bao giờ viết 'Despite of' (chỉ có 'In spite of')."},
        ],
        "common_mistakes": [
            {"wrong": "If she had checked carefully, she hadn't missed the train.", "right": "If she had checked carefully, she wouldn't have missed the train.", "why_vi": "Vế kết quả điều kiện loại 3 phải là 'would(n't) have + V3'."},
            {"wrong": "Despite of the high cost, many people buy smartphones.", "right": "Despite the high cost, many people buy smartphones.", "why_vi": "KHÔNG có 'Despite of' — chỉ dùng 'Despite' hoặc 'In spite of'."},
        ],
        "checklist_vi": [
            "Trong mệnh đề 'If' loại 1, mình đã bỏ 'will' chưa?",
            "Điều kiện loại 3 mình đã dùng đủ 'would(n't) have + V3' chưa?",
            "Mình có bao giờ viết thừa chữ 'of' sau 'Despite' không?",
        ],
        "quiz": [
            _q("easy", "If it _____ tomorrow, we will cancel the picnic.", ["A. rain", "B. rains", "C. will rain", "D. rained"], "B. rains", "Điều kiện loại 1: mệnh đề If chia hiện tại đơn."),
            _q("easy", "_____ the bad weather, they still enjoyed their holiday.", ["A. Although", "B. Despite", "C. Because", "D. However"], "B. Despite", "'the bad weather' là cụm danh từ → 'Despite'."),
            _q("easy", "If I _____ more money, I would buy a house near the beach.", ["A. have", "B. had", "C. will have", "D. would have"], "B. had", "Điều kiện loại 2 (giả định hiện tại) → 'had'."),
            _q("medium", "_____ working full time, she still practises English every night.", ["A. Although", "B. Even though", "C. Despite", "D. Because"], "C. Despite", "Sau chỗ trống là V-ing ('working') → 'Despite'."),
            _q("medium", "If he had practised speaking earlier, he _____ more confident in the test.", ["A. will feel", "B. felt", "C. would have felt", "D. had felt"], "C. would have felt", "Điều kiện loại 3: 'would have + V3'."),
            _q("medium", "Chọn câu ĐÚNG:", ["A. Despite of the noise, I slept well.", "B. In spite the noise, I slept well.", "C. Despite the noise, I slept well."], "C. Despite the noise, I slept well.", "'Despite' không có 'of'; 'In spite of' mới có 'of'."),
            _q("hard", "If cities _____ safer cycle lanes, more commuters would ride bikes.", ["A. build", "B. built", "C. had built", "D. will build"], "B. built", "Vế sau là 'would ride' (Loại 2) → vế If chia quá khứ đơn ('built')."),
            _q("hard", "Unless you _____ regularly, it is hard to improve your speaking speed.", ["A. don't practise", "B. practise", "C. will practise", "D. practised"], "B. practise", "'Unless' = 'If ... not' nên không thêm 'don't' nữa."),
            _q("hard", "If she hadn't set an alarm, she _____ the morning bus.", ["A. missed", "B. would miss", "C. wouldn't miss", "D. would have missed"], "D. would have missed", "Điều kiện loại 3 (trái quá khứ) → 'would have missed'."),
        ],
    },
    {
        "id": "gr-08",
        "code": "08",
        "title": "Khung mẫu câu ăn điểm chắc cho Speaking & Writing 5.0–5.5",
        "short_title": "Khung câu Writing & Speaking",
        "level": "Band 5.0–5.5",
        "goal_vi": "Sở hữu bộ khung câu sạch, dễ nhớ để ghép ý cực nhanh trong phòng thi mà không lo sai ngữ pháp.",
        "opening_example": {
            "en": "In my opinion, governments should invest more in public transport. Firstly, it helps reduce traffic congestion. For example, metro systems carry thousands of commuters every hour.",
            "vi": "Theo tôi, chính phủ nên đầu tư thêm vào giao thông công cộng. Thứ nhất, nó giúp giảm ùn tắc. Ví dụ, hệ thống tàu điện chở hàng nghìn người đi làm mỗi giờ.",
            "note_vi": "Đoạn 3 câu chuẩn cấu trúc PEEL: Quan điểm → Lý do → Ví dụ cụ thể — đủ chắc mốc Band 5.5–6.0!",
        },
        "summary_vi": (
            "Bí quyết lấy IELTS 5.0–5.5 nhẹ nhàng nhất: đừng cố viết câu hoa mỹ khi chưa chắc ngữ pháp. "
            "Hãy dùng đúng bộ khung câu chuẩn bên dưới cho mọi đề Writing Task 2 và Speaking Part 1–3!"
        ),
        "main_structure": {
            "title": "Công thức 4 bước viết 1 đoạn thân bài (PEEL)",
            "pattern": "P (Point):   Firstly, one main reason is that...\nE (Explain): This is because... / As a result, ...\nE (Example): For example, + S + V...\nL (Link):    Therefore, ...",
            "note_vi": "Chỉ cần áp dụng khung này 2 lần là có ngay 2 đoạn thân bài 250+ từ cực kỳ mạch lạc.",
        },
        "step_analysis": [
            {"step": "01", "title": "Mở bài Writing Task 2 chỉ cần 2 câu", "desc": "Câu 1: Paraphrase đề. Câu 2: Nêu rõ quan điểm ('In my opinion, ...' / 'I partly agree that...')."},
            {"step": "02", "title": "Speaking Part 1 trả lời theo khung 3 câu", "desc": "Trả lời thẳng → Thêm lý do ('because...') → Thêm ví dụ nhỏ ('For instance, last week...')."},
            {"step": "03", "title": "Kết bài Writing gói gọn trong 1 câu phức", "desc": "'In conclusion, although [mặt kia], I believe that [quan điểm của bạn].'"},
        ],
        "formulas": [
            {"label": "Nêu quan điểm", "pattern": "In my opinion, ... / I strongly believe that ...", "example": "In my opinion, schools should teach practical skills like budgeting.", "vi": "Theo tôi, trường học nên dạy các kỹ năng thực tế như quản lý tiền bạc.", "note_vi": "Không lặp 'In my opinion, I think...'."},
            {"label": "Mở đầu lý do", "pattern": "Firstly, ... / Another key reason is that ...", "example": "Firstly, online courses allow students to learn at their own pace.", "vi": "Thứ nhất, khóa học online cho phép học viên học theo tốc độ riêng.", "note_vi": "Giúp bài viết tăng điểm Coherence & Cohesion ngay lập tức."},
            {"label": "Cho ví dụ chuẩn", "pattern": "For example, + S + V...", "example": "For example, many workers listen to English lessons during their commute.", "vi": "Ví dụ, nhiều người đi làm nghe bài học tiếng Anh trên đường đi làm.", "note_vi": "Sau 'For example,' phải viết 1 câu đầy đủ S + V."},
            {"label": "Kết luận ghi điểm", "pattern": "In conclusion, although X, I believe that Y.", "example": "In conclusion, although remote work has drawbacks, I believe its benefits are greater.", "vi": "Tóm lại, dù làm việc từ xa có hạn chế, tôi tin lợi ích của nó lớn hơn.", "note_vi": "1 câu kết gọn + 1 câu phức chuẩn!"},
        ],
        "common_mistakes": [
            {"wrong": "In my opinion, I think that exercise is very important.", "right": "In my opinion, exercise is very important.", "why_vi": "Lặp nghĩa giữa 'In my opinion' và 'I think' — chỉ chọn 1."},
            {"wrong": "For example, reading books, playing sports.", "right": "For example, students can read books or play sports.", "why_vi": "Sau 'For example,' không được liệt kê cụm từ cụt — phải là 1 câu đầy đủ."},
        ],
        "checklist_vi": [
            "Mỗi đoạn thân bài Writing đã đủ Lý do + Giải thích + Ví dụ chưa?",
            "Sau 'For example,' mình đã viết 1 câu có Chủ ngữ & Động từ chưa?",
            "Khi trả lời Speaking Part 1, mình đã nói ít nhất 2–3 câu thay vì chỉ 'Yes/No' chưa?",
        ],
        "quiz": [
            _q("easy", "Câu nào nêu quan điểm ĐÚNG và không lặp nghĩa?", ["A. In my opinion, I think parks are vital.", "B. In my opinion, I am agree parks are vital.", "C. In my opinion, public parks are vital for city life."], "C. In my opinion, public parks are vital for city life.", "Tránh lặp 'In my opinion + I think' và tránh 'I am agree'."),
            _q("easy", "Chọn câu đưa ví dụ ĐÚNG ngữ pháp:", ["A. For example, cars and motorbikes.", "B. For example, many commuters now choose electric bikes.", "C. Such as, many commuters ride bikes."], "B. For example, many commuters now choose electric bikes.", "Sau 'For example,' luôn viết câu đầy đủ S + V."),
            _q("easy", "Câu trả lời Speaking Part 1 nào đạt mốc 5.5+ cho câu hỏi 'Do you like cooking?'", ["A. Yes, I do.", "B. Yes, I enjoy cooking because it saves money. For instance, I usually cook dinner after work.", "C. Cooking is food."], "B. Yes, I enjoy cooking because it saves money. For instance, I usually cook dinner after work.", "Đủ khung: Trả lời trực tiếp + Lý do + Ví dụ."),
            _q("medium", "Chọn câu kết bài Writing Task 2 ĐÚNG ngữ pháp:", ["A. In conclusion, although smartphones have drawbacks, I believe they are useful.", "B. In conclusion, although smartphones have drawbacks, but they are useful.", "C. In conclusion, despite smartphones have drawbacks, they are useful."], "A. In conclusion, although smartphones have drawbacks, I believe they are useful.", "Đúng cấu trúc 'although + S + V, S + V'."),
            _q("medium", "Cụm nào dùng đúng để liệt kê cụm danh từ (không cần S + V)?", ["A. For example, + cụm danh từ cụt", "B. ..., such as apples and bananas.", "C. However, apples and bananas."], "B. ..., such as apples and bananas.", "Liệt kê danh từ dùng 'such as'; viết cả câu ví dụ dùng 'For example,'."),
            _q("medium", "Điền từ nối kết quả phù hợp: 'Public buses are affordable. _____, more students use them.'", ["A. Although", "B. Therefore", "C. Because", "D. Despite"], "B. Therefore", "Nối 2 câu chỉ kết quả đứng đầu câu 2 → 'Therefore,'."),
            _q("hard", "Cách paraphrase tự nhiên cho 'Many people think that university should be free':", ["A. Many humans thinking university is free.", "B. Some people argue that higher education should be free of charge.", "C. University is free for everybody."], "B. Some people argue that higher education should be free of charge.", "Đổi 'think' → 'argue', 'university' → 'higher education', 'free' → 'free of charge'."),
            _q("hard", "Trong Writing Task 1, câu Overview KHÔNG nên chứa thứ gì?", ["A. Xu hướng chung (tăng hay giảm)", "B. Giá trị cao nhất / thấp nhất", "C. Số liệu phần trăm chi tiết từng năm"], "C. Số liệu phần trăm chi tiết từng năm", "Overview chỉ nêu bức tranh tổng thể; số liệu chi tiết đưa vào 2 đoạn Thân bài."),
            _q("hard", "Từ nối nào thay thế tốt cho 'But' ở đầu một câu mới trong Writing?", ["A. However,", "B. So,", "C. Because,", "D. Such as,"], "A. However,", "Đầu câu mới đối lập dùng 'However,' trang trọng hơn 'But'."),
        ],
    },
]
