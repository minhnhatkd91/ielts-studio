"""Grammar Lessons 01–08: Stage 1 (Core Sentence Frame) & Stage 2A (Clauses) for IELTS 3.5 -> 5.5."""

from __future__ import annotations

from typing import Any


def _q(tier: str, q: str, options: list[str], correct: str, explain_vi: str) -> dict[str, Any]:
    return {"tier": tier, "q": q, "options": options, "correct": correct, "explain_vi": explain_vi}


def _p(ptype: str, prompt_vi: str, source_en: str, sample_en: str, keywords: list[str], hint_vi: str) -> dict[str, Any]:
    """Active production drill: rewrite / combine / fix / translate."""
    return {
        "type": ptype,
        "prompt_vi": prompt_vi,
        "source_en": source_en,
        "sample_en": sample_en,
        "keywords": keywords,
        "hint_vi": hint_vi,
    }


GRAMMAR_PART_1: list[dict[str, Any]] = [
    {
        "id": "gr-01",
        "code": "01",
        "stage": "Chặng 1 · Nền câu & Thì (4.0→4.5)",
        "title": "Từ loại (Word Forms: Danh / Động / Tính / Trạng)",
        "short_title": "Từ loại (Word Forms)",
        "level": "Band 4.0–5.0",
        "goal_vi": "Nhận diện nhanh vị trí Danh/Động/Tính/Trạng để đoán chính xác từ điền chỗ trống Listening/Reading và tránh lỗi viết sai loại từ.",
        "opening_example": {
            "en": "Regular exercise significantly improves students' physical health.",
            "vi": "Tập thể dục đều đặn cải thiện đáng kể sức khỏe thể chất của học sinh.",
            "note_vi": "Tính từ (Regular) + Danh từ (exercise) + Trạng từ (significantly) + Động từ (improves) + Tính từ (physical) + Danh từ (health).",
        },
        "summary_vi": (
            "Lỗi dùng sai từ loại (ví dụ viết 'I am health' thay vì 'healthy', hoặc 'important' thay vì 'importance') "
            "khiến điểm Ngữ pháp & Từ vựng tụt mạnh, đồng thời làm bạn điền sai câu Gap-fill trong Reading/Listening. "
            "Chỉ cần thuộc 4 vị trí vàng của Danh – Động – Tính – Trạng là bạn tự tin hơn hẳn."
        ),
        "main_structure": {
            "title": "4 vị trí vàng & hậu tố nhận diện nhanh",
            "pattern": "DANH TỪ (Noun: -tion, -ment, -ness, -ity, -er): sau a/an/the, tính từ, giới từ (in/of/for)\nTÍNH TỪ (Adj: -ful, -less, -ous, -al, -ive, -able): trước danh từ, sau be / become / feel / seem\nĐỘNG TỪ (Verb: -ize, -ate, -ify): đứng ngay sau chủ ngữ hoặc động từ khuyết thiếu (can/should)\nTRẠNG TỪ (Adv: Adj + -ly): bổ nghĩa cho động từ (work efficiently) hoặc tính từ (extremely useful)",
            "note_vi": "Khi điền chỗ trống Listening/Reading, luôn nhìn 2 từ trước và 1 từ sau chỗ trống để đoán từ loại TRƯỚC khi nghe/đọc.",
        },
        "step_analysis": [
            {"step": "01", "title": "Nhìn từ đứng ngay trước chỗ trống", "desc": "Thấy 'a / an / the / my / this / of' → gần như chắc chắn cần Cụm Danh từ (hoặc Tính từ + Danh từ)."},
            {"step": "02", "title": "Kiểm tra động từ 'be' hay động từ thường", "desc": "Sau 'is/are/become/feel' dùng Tính từ (is important). Bổ nghĩa động từ thường dùng Trạng từ (grow rapidly)."},
            {"step": "03", "title": "Chú ý từ ngoại lệ hay bẫy", "desc": "'friendly, costly, daily' có đuôi -ly nhưng là TÍNH TỪ; 'fast, hard, late' vừa là tính từ vừa là trạng từ."},
        ],
        "formulas": [
            {"label": "Tính từ + Danh từ", "pattern": "a/an/the + Adj + N", "example": "Online learning offers a flexible schedule for workers.", "vi": "Học trực tuyến mang lại lịch trình linh hoạt cho người đi làm.", "note_vi": "flexible (adj) bổ nghĩa cho schedule (n)."},
            {"label": "be / become + Tính từ", "pattern": "S + be/become + Adj", "example": "Air pollution has become serious in major cities.", "vi": "Ô nhiễm không khí đã trở nên nghiêm trọng ở các thành phố lớn.", "note_vi": "Không dùng trạng từ 'seriously' sau 'become'."},
            {"label": "Động từ + Trạng từ", "pattern": "S + V + Adv", "example": "House prices increased sharply between 2015 and 2024.", "vi": "Giá nhà tăng mạnh từ năm 2015 đến 2024.", "note_vi": "Cực quan trọng cho Writing Task 1."},
            {"label": "Giới từ + Danh từ / V-ing", "pattern": "in / of / for / by + N", "example": "Education plays a key role in economic development.", "vi": "Giáo dục đóng vai trò then chốt trong phát triển kinh tế.", "note_vi": "Sau giới từ 'in' là cụm danh từ 'economic development'."},
        ],
        "common_mistakes": [
            {"wrong": "Internet is very convenience for students.", "right": "The internet is very convenient for students.", "why_vi": "Sau 'is very' cần tính từ 'convenient', không dùng danh từ 'convenience'."},
            {"wrong": "She speaks English very fluent.", "right": "She speaks English very fluently.", "why_vi": "Bổ nghĩa cho động từ thường 'speaks' phải dùng trạng từ 'fluently'."},
            {"wrong": "Many people care about the important of sleep.", "right": "Many people care about the importance of sleep.", "why_vi": "Giữa 'the ... of' bắt buộc là danh từ 'importance'."},
        ],
        "checklist_vi": [
            "Mình phân biệt được khi nào dùng Tính từ (sau be/trước danh từ) và Trạng từ (bổ nghĩa động từ)?",
            "Mình biết nhìn 2 từ quanh chỗ trống để đoán từ loại khi làm Listening/Reading?",
            "Mình đã tự viết lại đủ 4 câu thực hành ở tab Luyện viết bên cạnh chưa?",
        ],
        "quiz": [
            _q("easy", "Chọn từ loại đúng: 'Reading books is very _____ for children.'", ["A. benefit", "B. beneficial", "C. beneficially"], "B. beneficial", "Sau 'is very' cần tính từ 'beneficial'."),
            _q("easy", "Chọn từ loại đúng: 'The number of tourists rose _____ in July.'", ["A. sharp", "B. sharpen", "C. sharply"], "C. sharply", "Bổ nghĩa động từ 'rose' cần trạng từ 'sharply'."),
            _q("easy", "Chọn từ loại đúng: 'The government should invest in public _____.'", ["A. transport", "B. transportable", "C. transportingly"], "A. transport", "Sau tính từ 'public' cần danh từ 'transport'."),
            _q("medium", "Trong bài Listening: 'You will receive a _____ confirmation by email.' Chỗ trống cần loại từ nào?", ["A. Động từ", "B. Tính từ hoặc Danh từ ghép", "C. Trạng từ"], "B. Tính từ hoặc Danh từ ghép", "Giữa 'a' và danh từ 'confirmation' cần tính từ/bổ ngữ danh từ (VD: written/booking)."),
            _q("medium", "Chọn câu ĐÚNG từ loại:", ["A. Technology has changed our daily life dramatically.", "B. Technology has changed our daily life dramatic.", "C. Technology has changed our daily live dramatically."], "A. Technology has changed our daily life dramatically.", "'life' (danh từ) + 'dramatically' (trạng từ bổ nghĩa 'changed')."),
            _q("medium", "Điền từ đúng: 'Parents have a strong _____ on their children's habits.'", ["A. influential", "B. influence", "C. influentially"], "B. influence", "Sau 'a strong' cần danh từ 'influence'."),
            _q("hard", "Chọn câu KHÔNG sai từ loại:", ["A. The staff at the hotel were very friendly and helpful.", "B. He works very hardly to support his family.", "C. The city grew economy in the last decade."], "A. The staff at the hotel were very friendly and helpful.", "'friendly' là tính từ; 'hardly' nghĩa là 'hầu như không', còn 'work hard' mới đúng."),
            _q("hard", "Điền đúng dạng từ của 'ENVIRONMENT': 'Plastic waste causes serious _____ damage.'", ["A. environment", "B. environmental", "C. environmentally"], "B. environmental", "Trước danh từ 'damage' cần tính từ 'environmental'."),
            _q("hard", "Sửa lỗi từ loại: 'A good diet is essential for maintaining healthy.'", ["A. Đổi 'essential' → 'essentially'", "B. Đổi 'healthy' → 'health'", "C. Đổi 'diet' → 'dietary'"], "B. Đổi 'healthy' → 'health'", "Sau ngoại động từ 'maintaining' cần danh từ 'health' (hoặc 'good health')."),
        ],
        "production": [
            _p("fix", "Sửa lỗi sai từ loại trong câu sau:", "Online courses are very popularity because they save time.", "Online courses are very popular because they save time.", ["popular"], "Sau 'are very' đổi danh từ 'popularity' thành tính từ 'popular'."),
            _p("fix", "Sửa lỗi sai từ loại trong câu sau:", "The population of the city increased rapid from 2010 to 2020.", "The population of the city increased rapidly from 2010 to 2020.", ["rapidly"], "Bổ nghĩa cho động từ 'increased' cần trạng từ 'rapidly'."),
            _p("rewrite", "Viết lại câu dùng danh từ 'importance' (bắt đầu bằng 'Many teachers emphasise the...'):", "Many teachers think that teamwork is important.", "Many teachers emphasise the importance of teamwork.", ["importance", "of"], "Cấu trúc: the importance of + Noun."),
            _p("translate", "Dịch sang tiếng Anh (chú ý đúng từ loại Danh/Tính/Trạng):", "Giao thông công cộng giúp giảm ô nhiễm không khí một cách hiệu quả.", "Public transport helps reduce air pollution effectively.", ["public transport", "effectively"], "Dùng trạng từ 'effectively' ở cuối câu."),
        ],
    },
    {
        "id": "gr-02",
        "code": "02",
        "stage": "Chặng 1 · Nền câu & Thì (4.0→4.5)",
        "title": "Danh từ đếm được / Không đếm được & Mạo từ (a / an / the / Ø)",
        "short_title": "Danh từ & Mạo từ",
        "level": "Band 4.0–5.0",
        "goal_vi": "Hết sạch lỗi viết danh từ đếm được số ít đứng trơ trọi (thiếu a/an/the hoặc -s) và không thêm -s vào danh từ không đếm được kinh điển.",
        "opening_example": {
            "en": "Students need accurate information and a quiet space to study effectively.",
            "vi": "Học sinh cần thông tin chính xác và một không gian yên tĩnh để học hiệu quả.",
            "note_vi": "'information' không đếm được (không thêm -s, không dùng 'an'); 'space' đếm được số ít nên có 'a'.",
        },
        "summary_vi": (
            "Người Việt cực hay sai 2 lỗi này trong Writing & Speaking: (1) viết 'Student should have good job' "
            "(danh từ đếm được số ít bị bỏ trần không có mạo từ hay -s) và (2) thêm '-s' vào các danh từ không đếm được "
            "hay ra thi như 'information, advice, equipment, research, traffic, pollution, knowledge'."
        ),
        "main_structure": {
            "title": "Quy tắc thép khi dùng Danh từ trong IELTS",
            "pattern": "Danh từ đếm được số ít: KHÔNG BAO GIỜ đứng một mình → a/an/the/this/my + N (hoặc đổi sang số nhiều N-s)\nDanh từ không đếm được: KHÔNG dùng a/an, KHÔNG thêm -s, đi với động từ SỐ ÍT\nNói chung chung (General): Danh từ số nhiều không 'the' (Cars cause pollution.) HOẶC Không đếm được không 'the' (Education is vital.)\nĐã xác định rõ: dùng 'the' (The cars in my city are old. / The pollution in Hanoi...)",
            "note_vi": "Gặp 'many' + danh từ số nhiều đếm được; 'much / a great deal of' + danh từ không đếm được.",
        },
        "step_analysis": [
            {"step": "01", "title": "Kiểm tra mọi danh từ đếm được số ít", "desc": "Mỗi khi viết 'student, car, problem, job, city', tự hỏi ngay: đã có 'a/an/the/my' chưa, hay nên thêm '-s'?"},
            {"step": "02", "title": "Thuộc lòng 10 danh từ không đếm được bẫy", "desc": "information, advice, research, equipment, furniture, traffic, pollution, knowledge, homework, accommodation."},
            {"step": "03", "title": "Phân biệt nói chung vs nói cụ thể", "desc": "Nói chung: 'Children love games.' (không the). Nói cụ thể: 'The children in this school love games.' (có the)."},
        ],
        "formulas": [
            {"label": "Nói chung chung (không 'the')", "pattern": "Plural N / Uncountable N + V", "example": "Young people often spend too much time on smartphones.", "vi": "Người trẻ thường dành quá nhiều thời gian cho điện thoại thông minh.", "note_vi": "Không viết 'The young people' hay 'the smartphones' khi nói chung."},
            {"label": "Đã xác định (dùng 'the')", "pattern": "the + N + (of / in / which...)", "example": "The cost of living in big cities is rising.", "vi": "Chi phí sinh hoạt ở các thành phố lớn đang tăng.", "note_vi": "Có cụm 'of living' xác định rõ nên dùng 'The'."},
            {"label": "Lượng từ cho không đếm được", "pattern": "much / little / a piece of + Unc. N", "example": "My teacher gave me some useful advice before the exam.", "vi": "Giáo viên đã cho tôi vài lời khuyên hữu ích trước kỳ thi.", "note_vi": "Không viết 'an advice' hay 'advices'."},
            {"label": "So sánh nhất & Số thứ tự", "pattern": "the + most/best/first/main + N", "example": "Traffic congestion is the biggest problem in my hometown.", "vi": "Tắc đường là vấn đề lớn nhất ở quê tôi.", "note_vi": "Trước so sánh nhất luôn có 'the'."},
        ],
        "common_mistakes": [
            {"wrong": "We can find many useful informations on the internet.", "right": "We can find a lot of useful information on the internet.", "why_vi": "'information' là danh từ không đếm được — không dùng 'many' và không thêm '-s'."},
            {"wrong": "University student should learn foreign language.", "right": "University students should learn a foreign language.", "why_vi": "Cả 'student' và 'language' đều đếm được nên không được đứng trần."},
            {"wrong": "The technology makes the life easier.", "right": "Technology makes life easier.", "why_vi": "Khi nói chung về công nghệ và cuộc sống, bỏ 'the'."},
        ],
        "checklist_vi": [
            "Mình đã thuộc 10 danh từ không đếm được hay bị thêm -s nhầm chưa?",
            "Khi viết bài, mình có kiểm tra xem danh từ đếm được số ít có bị thiếu 'a/an/the' hoặc '-s' không?",
            "Mình phân biệt được khi nào dùng 'the' và khi nào bỏ 'the' khi nói chung?",
        ],
        "quiz": [
            _q("easy", "Chọn câu ĐÚNG:", ["A. She gave me a good advice.", "B. She gave me some good advice.", "C. She gave me many good advices."], "B. She gave me some good advice.", "'advice' không đếm được → dùng 'some advice'."),
            _q("easy", "Điền mạo từ đúng: 'I want to find _____ part-time job this summer.'", ["A. a", "B. an", "C. Ø (không điền)"], "A. a", "'part-time job' đếm được số ít, nhắc lần đầu → dùng 'a'."),
            _q("easy", "Chọn từ lượng đúng: 'There is too _____ traffic during rush hour.'", ["A. many", "B. much", "C. a few"], "B. much", "'traffic' không đếm được → 'too much traffic'."),
            _q("medium", "Chọn câu ĐÚNG khi nói chung chung trong Writing Task 2:", ["A. The education plays important role in society.", "B. Education plays an important role in society.", "C. An education plays the important role in a society."], "B. Education plays an important role in society.", "'Education' nói chung không dùng 'the'; 'an important role' đủ mạo từ."),
            _q("medium", "Danh từ nào sau đây KHÔNG ĐẾM ĐƯỢC trong IELTS?", ["A. equipment", "B. suggestion", "C. facility"], "A. equipment", "'equipment' không đếm được (không viết 'equipments')."),
            _q("medium", "Chọn mạo từ đúng: '_____ air quality in industrial zones is getting worse.'", ["A. Ø", "B. A", "C. The"], "C. The", "Đã xác định cụ thể 'in industrial zones' → dùng 'The'."),
            _q("hard", "Chọn câu KHÔNG có lỗi mạo từ hay danh từ:", ["A. Modern hospitals need advanced medical equipments.", "B. Modern hospitals need advanced medical equipment.", "C. A modern hospital need advanced medical equipment."], "B. Modern hospitals need advanced medical equipment.", "'equipment' không thêm -s; 'Modern hospitals' số nhiều nói chung chuẩn xác."),
            _q("hard", "Điền đúng: 'He studied at _____ university in _____ United Kingdom.'", ["A. an / the", "B. a / the", "C. a / Ø"], "B. a / the", "'university' phát âm bắt đầu bằng /juː/ nên dùng 'a'; trước 'United Kingdom' dùng 'the'."),
            _q("hard", "Sửa câu lỗi: 'Online shopping saves time, which is main reason people like it.'", ["A. Thêm 'the' trước 'main reason'", "B. Đổi 'time' thành 'times'", "C. Thêm 'a' trước 'online shopping'"], "A. Thêm 'the' trước 'main reason'", "'main reason' đếm được số ít xác định → 'the main reason'."),
        ],
        "production": [
            _p("fix", "Sửa lỗi danh từ không đếm được & lượng từ:", "There are many useful informations and advices in this book.", "There is a lot of useful information and advice in this book.", ["information", "advice"], "Bỏ -s ở cả hai từ và chia động từ số ít 'is'."),
            _p("fix", "Sửa lỗi thiếu mạo từ / số nhiều:", "Government should build better public library for local resident.", "The government should build better public libraries for local residents.", ["the government", "libraries"], "Thêm 'The' trước government và thêm -s cho danh từ số nhiều."),
            _p("rewrite", "Viết lại câu bỏ 'the' thừa cho đúng kiểu nói chung chung:", "The fast food is bad for the health of the children.", "Fast food is bad for children's health.", ["fast food", "health"], "Nói chung chung về đồ ăn nhanh & sức khỏe không dùng 'the'."),
            _p("translate", "Dịch sang tiếng Anh (chú ý mạo từ và danh từ không đếm được):", "Tìm chỗ ở giá phải chăng là một vấn đề lớn đối với sinh viên.", "Finding affordable accommodation is a major problem for students.", ["accommodation", "a major problem"], "'accommodation' không đếm được (không -s); 'a major problem' cần 'a'."),
        ],
    },
    {
        "id": "gr-03",
        "code": "03",
        "stage": "Chặng 1 · Nền câu & Thì (4.0→4.5)",
        "title": "6 Thì dùng 95% trong IELTS 5.0–5.5",
        "short_title": "6 Thì cốt lõi IELTS",
        "level": "Band 4.5–5.5",
        "goal_vi": "Làm chủ 6 thì thực chiến nhất (Hiện tại đơn/tiếp diễn, Quá khứ đơn/tiếp diễn, Hiện tại hoàn thành, Tương lai) mà không bị loạn 12 thì.",
        "opening_example": {
            "en": "Online shopping has grown rapidly since 2015, and more consumers are using mobile apps today.",
            "vi": "Mua sắm trực tuyến đã tăng nhanh từ năm 2015, và ngày nay ngày càng nhiều người dùng ứng dụng di động.",
            "note_vi": "Kết hợp Hiện tại hoàn thành ('since 2015') + Hiện tại tiếp diễn ('today').",
        },
        "summary_vi": (
            "Bạn không cần học thuộc cả 12 thì phức tạp để chạm 5.5. Trong phòng thi IELTS, 95% câu Speaking & Writing "
            "xoay quanh đúng 6 thì: Hiện tại đơn (sự thật/quan điểm), Hiện tại tiếp diễn (xu hướng hiện nay), "
            "Quá khứ đơn (chuyện cũ / số liệu năm cũ Task 1), Quá khứ tiếp diễn (kể bối cảnh Speaking Part 2), "
            "Hiện tại hoàn thành (từ quá khứ đến nay) và Tương lai (will / be going to)."
        ),
        "main_structure": {
            "title": "Bản đồ 6 thì theo dấu hiệu thời gian",
            "pattern": "usually / nowadays / fact → Hiện tại đơn (V / V-s)\ncurrently / these days / trending → Hiện tại tiếp diễn (am/is/are + V-ing)\nin 2010 / last year / ago → Quá khứ đơn (V2/V-ed)\nwhile I was walking... (bối cảnh kể chuyện) → Quá khứ tiếp diễn (was/were + V-ing)\nsince / for / recently / over the past decade → Hiện tại hoàn thành (have/has + V3)\nin the future / by 2040 / plan → Tương lai (will V0 / be going to V0)",
            "note_vi": "Gặp mốc năm đã kết thúc (in 2015, between 2000 and 2020) trong Writing Task 1 → 100% dùng Quá khứ đơn.",
        },
        "step_analysis": [
            {"step": "01", "title": "Xem mốc thời gian đã ĐÓNG hay còn MỞ", "desc": "'in 2019' đã đóng → Quá khứ đơn. 'since 2019' kéo tới hiện tại → Hiện tại hoàn thành."},
            {"step": "02", "title": "Phối hợp Quá khứ đơn + Quá khứ tiếp diễn ở Speaking Part 2", "desc": "Hành động đang diễn ra (was studying) bị hành động ngắn cắt ngang (the power went out)."},
            {"step": "03", "title": "Giữ đồng nhất thì trong cùng một đoạn", "desc": "Tránh câu trước viết quá khứ, câu sau quên lại nhảy về hiện tại."},
        ],
        "formulas": [
            {"label": "Hiện tại đơn", "pattern": "S + V / V-s", "example": "Public buses reduce traffic congestion in big cities.", "vi": "Xe buýt công cộng giúp giảm tắc đường ở các thành phố lớn.", "note_vi": "Dùng cho lập luận chung Writing Task 2."},
            {"label": "Hiện tại tiếp diễn", "pattern": "S + am/is/are + V-ing", "example": "More young adults are choosing remote work these days.", "vi": "Ngày càng nhiều người trẻ đang chọn làm việc từ xa dạo gần đây.", "note_vi": "Mở bài Writing Task 2 nói về xu hướng."},
            {"label": "Quá khứ đơn & Tiếp diễn", "pattern": "While S + was/were + V-ing, S + V2", "example": "While we were hiking in Da Lat, it suddenly started to rain.", "vi": "Trong lúc chúng tôi đang leo núi ở Đà Lạt thì trời bỗng đổ mưa.", "note_vi": "Cực tự nhiên cho Speaking Part 2 kể kỷ niệm."},
            {"label": "Hiện tại hoàn thành", "pattern": "S + have/has + V3", "example": "Air quality has improved significantly since 2020.", "vi": "Chất lượng không khí đã cải thiện đáng kể từ năm 2020.", "note_vi": "Luôn dùng với since / for / over the past ten years."},
        ],
        "common_mistakes": [
            {"wrong": "I have visited Da Nang in 2022.", "right": "I visited Da Nang in 2022.", "why_vi": "Có mốc thời gian cụ thể đã kết thúc ('in 2022') → bắt buộc dùng Quá khứ đơn."},
            {"wrong": "I am living in Vietnam for five years.", "right": "I have lived in Vietnam for five years.", "why_vi": "Có 'for five years' kéo từ quá khứ tới nay → Hiện tại hoàn thành."},
            {"wrong": "In 2010, car usage rises to 60%.", "right": "In 2010, car usage rose to 60%.", "why_vi": "Task 1 năm cũ luôn chia quá khứ đơn."},
        ],
        "checklist_vi": [
            "Mình phân biệt chắc chắn khi nào dùng Quá khứ đơn vs Hiện tại hoàn thành?",
            "Mình biết dùng cặp Quá khứ tiếp diễn + Quá khứ đơn để kể chuyện trong Speaking Part 2?",
            "Mình nhớ kiểm tra mốc năm trong bảng số liệu Writing Task 1 trước khi viết?",
        ],
        "quiz": [
            _q("easy", "Chọn thì đúng: 'She _____ to work by bus every day.'", ["A. go", "B. goes", "C. is going"], "B. goes", "Thói quen hàng ngày ('every day') → Hiện tại đơn."),
            _q("easy", "Chọn thì đúng: 'In 2018, the company _____ 50 new staff.'", ["A. hired", "B. has hired", "C. hires"], "A. hired", "Mốc quá khứ đóng 'In 2018' → Quá khứ đơn."),
            _q("easy", "Chọn thì đúng: 'I _____ English since I was 12.'", ["A. study", "B. studied", "C. have studied"], "C. have studied", "Dấu hiệu 'since + mốc quá khứ' → Hiện tại hoàn thành."),
            _q("medium", "Điền động từ: 'While I _____ for the bus, I met my old teacher.'", ["A. waited", "B. was waiting", "C. have waited"], "B. was waiting", "Hành động đang diễn ra trong quá khứ bị cắt ngang → Quá khứ tiếp diễn."),
            _q("medium", "Chọn câu ĐÚNG cho biểu đồ năm 2005–2015:", ["A. Between 2005 and 2015, internet access increases sharply.", "B. Between 2005 and 2015, internet access increased sharply.", "C. Between 2005 and 2015, internet access has increased sharply."], "B. Between 2005 and 2015, internet access increased sharply.", "Giai đoạn 2005–2015 đã kết thúc hoàn toàn → Quá khứ đơn."),
            _q("medium", "Chọn câu ĐÚNG nói về xu hướng hiện nay:", ["A. Nowadays, more people are shopping online.", "B. Nowadays, more people shopped online.", "C. Nowadays, more people will shopped online."], "A. Nowadays, more people are shopping online.", "Xu hướng đang diễn ra → Hiện tại tiếp diễn."),
            _q("hard", "Chọn câu ĐÚNG ngữ pháp:", ["A. Technology has transformed education over the past decade.", "B. Technology transformed education since the past decade.", "C. Technology is transforming education in 2010."], "A. Technology has transformed education over the past decade.", "'over the past decade' đi chuẩn với Hiện tại hoàn thành."),
            _q("hard", "Hoàn thành câu dự đoán tương lai: 'By 2035, electric cars _____ much more common.'", ["A. are becoming", "B. became", "C. will become"], "C. will become", "Dự đoán tương lai với mốc 2035 → 'will become'."),
            _q("hard", "Phát hiện câu SAI thì:", ["A. I worked at a café two years ago.", "B. I have worked at this café for two years.", "C. I have worked at a café two years ago."], "C. I have worked at a café two years ago.", "'two years ago' không đi với Hiện tại hoàn thành."),
        ],
        "production": [
            _p("fix", "Sửa lỗi sai thì động từ:", "I have graduated from high school in 2021.", "I graduated from high school in 2021.", ["graduated"], "Có 'in 2021' → đổi sang Quá khứ đơn 'graduated'."),
            _p("combine", "Ghép 2 hành động dùng 'While' (Quá khứ tiếp diễn + Quá khứ đơn):", "I walked to school. I saw a traffic accident.", "While I was walking to school, I saw a traffic accident.", ["while", "was walking", "saw"], "Hành động dài dùng 'was walking', hành động ngắn dùng 'saw'."),
            _p("rewrite", "Viết lại câu dùng Hiện tại hoàn thành với 'since 2018':", "He started living in Ho Chi Minh City in 2018, and he still lives there.", "He has lived in Ho Chi Minh City since 2018.", ["has lived", "since 2018"], "Dùng 'has lived ... since 2018'."),
            _p("translate", "Dịch sang tiếng Anh (Task 1 quá khứ đơn):", "Từ năm 2010 đến năm 2020, lượng người đi xe đạp đã tăng mạnh.", "Between 2010 and 2020, the number of cyclists increased sharply.", ["increased", "2010", "2020"], "Chia quá khứ đơn 'increased' / 'rose'."),
        ],
    },
    {
        "id": "gr-04",
        "code": "04",
        "stage": "Chặng 1 · Nền câu & Thì (4.0→4.5)",
        "title": "Hòa hợp Chủ ngữ – Động từ (Tránh mất điểm oan)",
        "short_title": "Hòa hợp Chủ – Vị (SVA)",
        "level": "Band 4.5–5.5",
        "goal_vi": "Chia động từ số ít / số nhiều chuẩn xác kể cả khi chủ ngữ dài, có 'The number of', 'A number of', 'V-ing' hay 'Everyone'.",
        "opening_example": {
            "en": "The number of university students studying abroad has increased steadily.",
            "vi": "Số lượng sinh viên đại học đi du học đã tăng đều đặn.",
            "note_vi": "Chủ ngữ thật là 'The number' (số ít) nên chia 'has', không chia theo 'students'!",
        },
        "summary_vi": (
            "Đây là lỗi ngữ pháp xuất hiện dày đặc nhất ở bài Writing 4.5–5.0. Bí quyết chỉ có 1: "
            "luôn tìm ĐÚNG danh từ trung tâm của chủ ngữ (bỏ qua các cụm giới từ 'of / in / with...' đứng sau) trước khi chia động từ."
        ),
        "main_structure": {
            "title": "5 bẫy Hòa hợp Chủ – Vị hay gặp nhất trong IELTS",
            "pattern": "The number of + N(số nhiều)  →  V SỐ ÍT  (is / has / rises)\nA number of + N(số nhiều)    →  V SỐ NHIỀU (are / have / rise)\nV-ing (làm chủ ngữ)          →  V SỐ ÍT  (Reading books IS useful)\nEveryone / Everybody / Each  →  V SỐ ÍT  (Everyone NEEDS water)\nN1 + of/in/with + N2         →  Chia theo N1 (The cost of houses IS high)",
            "note_vi": "Gặp chủ ngữ dài, gạch nhẩm cụm 'of ... / in ...' đi là thấy ngay chủ ngữ thật!",
        },
        "step_analysis": [
            {"step": "01", "title": "Tìm chủ ngữ chính trước chữ 'of / in / with'", "desc": "'The quality of local schools' → chủ ngữ chính là 'quality' (số ít) → chia 'is'."},
            {"step": "02", "title": "Nhớ cặp đối lập The number vs A number", "desc": "'The number of' = Con số → số ít. 'A number of' = Nhiều → số nhiều."},
            {"step": "03", "title": "Chủ ngữ là V-ing luôn chia số ít", "desc": "'Learning foreign languages opens many doors' → chia 'opens' (có -s)."},
        ],
        "formulas": [
            {"label": "The number of", "pattern": "The number of + Plural N + V(singular)", "example": "The number of private cars in Hanoi is rising rapidly.", "vi": "Số lượng ô tô cá nhân ở Hà Nội đang tăng nhanh.", "note_vi": "Cực hay dùng ở Writing Task 1."},
            {"label": "A number of", "pattern": "A number of + Plural N + V(plural)", "example": "A number of students prefer studying in groups.", "vi": "Nhiều sinh viên thích học theo nhóm.", "note_vi": "'A number of' đồng nghĩa với 'Many'."},
            {"label": "V-ing làm chủ ngữ", "pattern": "V-ing (+ Object) + V(singular)", "example": "Spending too much time on phones harms teenagers' sleep.", "vi": "Dành quá nhiều thời gian cho điện thoại gây hại cho giấc ngủ thanh thiếu niên.", "note_vi": "Dù có 'phones' số nhiều, chủ ngữ thật là 'Spending' → 'harms'."},
            {"label": "There is / There are", "pattern": "There is + N(ít/KĐĐ) | There are + N(nhiều)", "example": "There are several reasons why traffic is worsening.", "vi": "Có vài lý do khiến giao thông ngày càng tệ đi.", "note_vi": "Động từ chia theo danh từ đứng SAU 'There is/are'."},
        ],
        "common_mistakes": [
            {"wrong": "The number of online shoppers have doubled.", "right": "The number of online shoppers has doubled.", "why_vi": "'The number of' luôn đi với động từ số ít ('has')."},
            {"wrong": "Playing video games are popular among teenagers.", "right": "Playing video games is popular among teenagers.", "why_vi": "Chủ ngữ V-ing ('Playing...') luôn chia số ít ('is')."},
            {"wrong": "Everyone want to have a well-paid job.", "right": "Everyone wants to have a well-paid job.", "why_vi": "'Everyone / Everybody / Someone' luôn là số ít → 'wants'."},
        ],
        "checklist_vi": [
            "Mình phân biệt dứt điểm 'The number of + V(ít)' và 'A number of + V(nhiều)'?",
            "Khi dùng V-ing làm chủ ngữ, mình nhớ chia động từ số ít chứ không nhìn danh từ ngay sát động từ?",
            "Mình nhớ 'Everyone / Each student / One of the reasons' đều đi với động từ số ít?",
        ],
        "quiz": [
            _q("easy", "Chọn động từ đúng: 'Everyone in my class _____ English.'", ["A. study", "B. studies", "C. are studying"], "B. studies", "'Everyone' luôn là chủ ngữ số ít."),
            _q("easy", "Chọn động từ đúng: 'There _____ two big parks near my house.'", ["A. is", "B. are", "C. has"], "B. are", "'two big parks' số nhiều → 'There are'."),
            _q("easy", "Chọn động từ đúng: 'Eating fast food every day _____ unhealthy.'", ["A. is", "B. are", "C. were"], "A. is", "Chủ ngữ V-ing ('Eating...') → số ít 'is'."),
            _q("medium", "Chọn động từ đúng: 'The number of tourists visiting Da Nang _____ grown rapidly.'", ["A. have", "B. has", "C. are"], "B. has", "'The number of' → chia số ít 'has'."),
            _q("medium", "Chọn động từ đúng: 'A number of graduates _____ struggling to find jobs.'", ["A. is", "B. are", "C. has"], "B. are", "'A number of' (= many) → chia số nhiều 'are'."),
            _q("medium", "Chọn động từ đúng: 'One of the main advantages of remote work _____ flexibility.'", ["A. is", "B. are", "C. were"], "A. is", "Chủ ngữ chính là 'One' → chia số ít 'is'."),
            _q("hard", "Chọn câu ĐÚNG ngữ pháp:", ["A. The level of air pollution in major cities are alarming.", "B. The level of air pollution in major cities is alarming.", "C. The levels of air pollution in major cities is alarming."], "B. The level of air pollution in major cities is alarming.", "Chủ ngữ chính là 'The level' (số ít) → 'is'."),
            _q("hard", "Chọn động từ đúng: 'Neither the manager nor the employees _____ happy with the new rule.'", ["A. is", "B. are", "C. was"], "B. are", "'Neither A nor B' chia động từ theo B ('the employees' → 'are')."),
            _q("hard", "Chọn câu KHÔNG lỗi hòa hợp Chủ–Vị:", ["A. Each of the students have their own laptop.", "B. Studying abroad bring many benefits.", "C. Travelling to new places broadens our minds."], "C. Travelling to new places broadens our minds.", "Chủ ngữ V-ing 'Travelling...' chia đúng số ít 'broadens'."),
        ],
        "production": [
            _p("fix", "Sửa lỗi chia động từ:", "The number of people who own cars have increased in recent years.", "The number of people who own cars has increased in recent years.", ["has increased"], "'The number of' luôn chia số ít → 'has increased'."),
            _p("fix", "Sửa lỗi chia động từ:", "One of the biggest problems in big cities are air pollution.", "One of the biggest problems in big cities is air pollution.", ["is air pollution"], "Chủ ngữ chính là 'One' → chia 'is'."),
            _p("rewrite", "Viết lại câu đưa V-ing ('Using public transport') lên làm chủ ngữ:", "It helps reduce traffic jams when people use public transport.", "Using public transport helps reduce traffic jams.", ["using public transport", "helps"], "V-ing làm chủ ngữ → động từ 'helps' có -s."),
            _p("translate", "Dịch sang tiếng Anh (dùng 'The number of'):", "Số lượng sinh viên học trực tuyến đang tăng nhanh.", "The number of students studying online is rising rapidly.", ["the number of", "is"], "Nhớ chia động từ số ít 'is rising / is increasing'."),
        ],
    },
    {
        "id": "gr-05",
        "code": "05",
        "stage": "Chặng 1 · Nền câu & Thì (4.0→4.5)",
        "title": "3 Loại câu cốt lõi (Câu đơn, Câu ghép, Câu phức & Comma Splice)",
        "short_title": "3 Loại câu & Nối câu",
        "level": "Band 4.5–5.5",
        "goal_vi": "Viết câu đúng chuẩn, chấm dứt hoàn toàn lỗi ghép 2 câu bằng dấu phẩy (Comma Splice) và lỗi dùng thừa 'Although... but / Because... so'.",
        "opening_example": {
            "en": "City life is convenient, but the cost of living is high.",
            "vi": "Cuộc sống thành thị rất tiện lợi, nhưng chi phí sinh hoạt lại cao.",
            "note_vi": "Hai vế độc lập nối sạch bằng ', but' thay vì chỉ dùng dấu phẩy.",
        },
        "summary_vi": (
            "Để chắc mốc IELTS 5.0–5.5, bạn KHÔNG cần câu dài ngoằng khó hiểu — chỉ cần kiểm soát chuẩn 3 loại câu: "
            "Câu đơn (Simple), Câu ghép (Compound với and/but/so), và Câu phức (Complex với because/although/when/which), "
            "và tuyệt đối không nối 2 mệnh đề độc lập chỉ bằng 1 dấu phẩy."
        ),
        "main_structure": {
            "title": "Nguyên tắc vàng khi nối 2 mệnh đề",
            "pattern": "Clause 1, + and / but / so + Clause 2\nAlthough / Because + Clause 1, + Clause 2\nClause 1. However, + Clause 2\nClause 1; however, + Clause 2",
            "note_vi": "1 câu chỉ có 1 động từ chính trừ khi có liên từ (and/but/so/because/although) hoặc mệnh đề quan hệ.",
        },
        "step_analysis": [
            {"step": "01", "title": "Đếm số cặp Chủ ngữ – Động từ", "desc": "Có 2 cặp S–V độc lập thì BẮT BUỘC có dấu chấm (.) hoặc liên từ nối."},
            {"step": "02", "title": "Chọn đúng 1 từ nối (không dùng kép)", "desc": "Đã dùng 'Although' thì bỏ 'but'. Đã dùng 'Because' thì bỏ 'so'."},
            {"step": "03", "title": "Kiểm tra dấu câu trước 'However'", "desc": "'However' là trạng từ nối — luôn đặt dấu chấm (.) hoặc chấm phẩy (;) trước nó."},
        ],
        "formulas": [
            {"label": "Câu đơn (Simple)", "pattern": "S + V + (O)", "example": "Many young people enjoy online shopping.", "vi": "Nhiều người trẻ thích mua sắm trực tuyến.", "note_vi": "Gọn, rõ ý, ít sai."},
            {"label": "Câu ghép (Compound)", "pattern": "Clause 1, and / but / so + Clause 2", "example": "The bus is cheap, so many students use it every day.", "vi": "Xe buýt rẻ nên nhiều sinh viên dùng nó mỗi ngày.", "note_vi": "Dấu phẩy + FANBOYS (for, and, nor, but, or, yet, so)."},
            {"label": "Câu phức (Complex)", "pattern": "Although / Because + S + V, S + V", "example": "Although my job is stressful, I still study English daily.", "vi": "Dù công việc áp lực, tôi vẫn học tiếng Anh mỗi ngày.", "note_vi": "Chỉ dùng 1 liên từ duy nhất."},
            {"label": "Chuyển ý với However", "pattern": "Clause 1. However, Clause 2", "example": "Studying online saves time. However, it requires self-discipline.", "vi": "Học online tiết kiệm thời gian. Tuy nhiên, nó đòi hỏi tính tự giác.", "note_vi": "Sau 'However' luôn có dấu phẩy."},
        ],
        "common_mistakes": [
            {"wrong": "Students use phones too much, it harms their sleep.", "right": "Students use phones too much, which harms their sleep.", "why_vi": "Lỗi Comma Splice — không nối 2 mệnh đề độc lập chỉ bằng dấu phẩy."},
            {"wrong": "Although the exam was hard, but I passed.", "right": "Although the exam was hard, I passed.", "why_vi": "Không dùng song song 'Although' và 'but'."},
            {"wrong": "Because traffic was heavy, so I arrived late.", "right": "Because traffic was heavy, I arrived late.", "why_vi": "Không dùng song song 'Because' và 'so'."},
        ],
        "checklist_vi": [
            "Mình đã kiểm tra xem có ghép 2 câu chỉ bằng dấu phẩy (Comma Splice) không?",
            "Mình có lỡ viết 'Although ... but' hoặc 'Because ... so' không?",
            "Trước 'However / Therefore' mình đã đặt dấu chấm (.) hoặc chấm phẩy (;) chưa?",
        ],
        "quiz": [
            _q("easy", "Chọn câu ghép ĐÚNG ngữ pháp:", ["A. Fast food is cheap, it is unhealthy.", "B. Fast food is cheap, but it is unhealthy.", "C. Fast food is cheap, however, it is unhealthy."], "B. Fast food is cheap, but it is unhealthy.", "Câu ghép chuẩn nối bằng ', but'."),
            _q("easy", "Chọn câu phức ĐÚNG ngữ pháp:", ["A. Because it rained, so we stayed home.", "B. Because it rained, we stayed home.", "C. It rained, we stayed home."], "B. Because it rained, we stayed home.", "Không dùng 'so' khi đã có 'Because'."),
            _q("easy", "Điền từ nối: 'I was tired, _____ I went to bed early.'", ["A. although", "B. because", "C. so"], "C. so", "Chỉ kết quả sau dấu phẩy → 'so'."),
            _q("medium", "Chọn câu viết ĐÚNG dấu câu với 'however':", ["A. Remote work is flexible, however, it can feel lonely.", "B. Remote work is flexible. However, it can feel lonely.", "C. Although remote work is flexible. However, it is lonely."], "B. Remote work is flexible. However, it can feel lonely.", "Trước 'However' bắt buộc là dấu chấm hoặc chấm phẩy."),
            _q("medium", "Câu nào KHÔNG mắc lỗi Comma Splice?", ["A. Many people drive cars, traffic gets worse.", "B. Many people drive cars, so traffic gets worse.", "C. Many people drive cars, therefore traffic gets worse."], "B. Many people drive cars, so traffic gets worse.", "'so' là liên từ đẳng lập hợp lệ."),
            _q("medium", "Sửa câu lỗi: 'Although she studied hard, but she failed.'", ["A. Bỏ 'Although' hoặc bỏ 'but'", "B. Đổi 'hard' thành 'hardly'", "C. Đổi 'failed' thành 'fail'"], "A. Bỏ 'Although' hoặc bỏ 'but'", "Chỉ giữ 1 liên từ nhượng bộ."),
            _q("hard", "Cách sửa tự nhiên nhất cho: 'Students spend hours on TikTok, it reduces their focus.'", ["A. Students spend hours on TikTok, that reduces their focus.", "B. Students spend hours on TikTok, which reduces their focus.", "C. Students spend hours on TikTok, reducing it their focus."], "B. Students spend hours on TikTok, which reduces their focus.", "', which + V' thay cho cả mệnh đề trước."),
            _q("hard", "Chọn câu đúng dấu câu nhất:", ["A. Public buses are affordable; however, they are often crowded.", "B. Public buses are affordable, however, they are often crowded.", "C. Although public buses are affordable; however, they are crowded."], "A. Public buses are affordable; however, they are often crowded.", "Dùng '; however,' nối 2 mệnh đề tương phản rất gọn."),
            _q("hard", "Câu nào là câu hoàn chỉnh (không bị cụt mệnh đề)?", ["A. Because many people live in cities.", "B. Although the weather was cold and rainy all week.", "C. Although the weather was cold, we still enjoyed our trip."], "C. Although the weather was cold, we still enjoyed our trip.", "A & B là mệnh đề phụ thiếu mệnh đề chính (Fragment)."),
        ],
        "production": [
            _p("fix", "Sửa lỗi Comma Splice trong câu sau (dùng ', so' hoặc '. Therefore,'):", "Traffic in my city is terrible, I prefer taking the metro.", "Traffic in my city is terrible, so I prefer taking the metro.", ["so", "metro"], "Không nối 2 câu độc lập chỉ bằng dấu phẩy."),
            _p("fix", "Sửa lỗi dùng kép liên từ:", "Although online shopping is convenient, but some products have poor quality.", "Although online shopping is convenient, some products have poor quality.", ["although", "some products"], "Bỏ chữ 'but' đi."),
            _p("combine", "Ghép 2 câu đơn thành 1 câu phức với ', which':", "People eat too much fast food. This leads to obesity.", "People eat too much fast food, which leads to obesity.", ["which leads"], "Thay '. This' bằng ', which'."),
            _p("translate", "Dịch sang tiếng Anh (dùng '. However,' đúng dấu câu):", "Làm việc tại nhà giúp tiết kiệm thời gian. Tuy nhiên, nó có thể gây cảm giác cô đơn.", "Working from home saves time. However, it can feel lonely.", ["however,"], "Đặt dấu chấm trước However và dấu phẩy sau However."),
        ],
    },
    {
        "id": "gr-06",
        "code": "06",
        "stage": "Chặng 2 · Mở rộng & Mệnh đề (4.5→5.0)",
        "title": "Cấu trúc Động từ (Verb Patterns: V-ing / to V / V0)",
        "short_title": "Cấu trúc Động từ",
        "level": "Band 4.5–5.5",
        "goal_vi": "Dùng đúng hoàn toàn các động từ hay gặp nhất (suggest, enjoy, avoid, allow, encourage, make, let, spend time, be used to).",
        "opening_example": {
            "en": "I suggest practising speaking every day instead of waiting until the exam.",
            "vi": "Tôi gợi ý luyện nói mỗi ngày thay vì đợi đến sát ngày thi.",
            "note_vi": "'suggest + V-ing' và sau giới từ 'of' luôn là 'V-ing' ('waiting').",
        },
        "summary_vi": (
            "Lỗi sau 'suggest / enjoy / avoid' lại điền 'to V', hoặc sau 'make / let' lại điền 'to V' rất hay làm tụt điểm "
            "Grammar xuống 5.0. Gom hết về đúng 4 nhóm dưới đây là bạn tránh được 90% bẫy."
        ),
        "main_structure": {
            "title": "4 nhóm Verb Patterns bắt buộc thuộc",
            "pattern": "Nhóm 1 (+ V-ing): enjoy, avoid, suggest, consider, finish, keep, spend time + V-ing\nNhóm 2 (+ to V): want, decide, hope, plan, refuse, afford, manage + to V\nNhóm 3 (+ O + to V): allow, encourage, advise, force, help + O + to V\nNhóm 4 (+ O + V0): make / let + O + V0  |  Giới từ (in, on, of, by, about, look forward to) + V-ing",
            "note_vi": "Đặc biệt nhớ: KHÔNG viết 'suggest someone to do' — dùng 'suggest + V-ing' hoặc 'suggest that S + should + V0'.",
        },
        "step_analysis": [
            {"step": "01", "title": "Sau mọi giới từ là V-ing", "desc": "interested IN learning, good AT speaking, instead OF driving, look forward TO meeting."},
            {"step": "02", "title": "Phân biệt allow/encourage có tân ngữ hay không", "desc": "allow + V-ing (allow parking) vs allow + O + to V (allow students to bring phones)."},
            {"step": "03", "title": "Cảnh giác cặp 'used to V0' vs 'be used to V-ing'", "desc": "'used to live' = từng sống (quá khứ); 'am used to waking up early' = quen với việc dậy sớm."},
        ],
        "formulas": [
            {"label": "suggest + V-ing / that", "pattern": "suggest + V-ing  |  suggest that S + (should) V0", "example": "I suggest taking the train to avoid heavy traffic.", "vi": "Tôi gợi ý đi tàu để tránh kẹt xe.", "note_vi": "Không dùng 'suggest to take'."},
            {"label": "encourage / allow + O + to V", "pattern": "V + Object + to V", "example": "Schools should encourage children to read more books.", "vi": "Nhà trường nên khuyến khích trẻ đọc nhiều sách hơn.", "note_vi": "Rất hay dùng viết giải pháp Writing Task 2."},
            {"label": "make / let + O + V0", "pattern": "make / let + O + V0 (không 'to')", "example": "Heavy homework makes many students feel stressed.", "vi": "Bài tập về nhà nhiều khiến nhiều học sinh cảm thấy căng thẳng.", "note_vi": "Không viết 'makes students to feel'."},
            {"label": "spend time / money + V-ing", "pattern": "spend + time/money + V-ing", "example": "Teenagers spend hours watching short videos online.", "vi": "Thanh thiếu niên dành hàng giờ xem video ngắn trực tuyến.", "note_vi": "Không dùng 'spend hours to watch'."},
        ],
        "common_mistakes": [
            {"wrong": "My teacher suggested me to practice listening daily.", "right": "My teacher suggested practising listening daily.", "why_vi": "'suggest' không đi với 'O + to V'."},
            {"wrong": "Social media makes young people to feel anxious.", "right": "Social media makes young people feel anxious.", "why_vi": "Sau 'make + O' là động từ nguyên mẫu không 'to'."},
            {"wrong": "I look forward to hear from you soon.", "right": "I look forward to hearing from you soon.", "why_vi": "'to' ở đây là giới từ → theo sau là V-ing ('hearing')."},
        ],
        "checklist_vi": [
            "Mình đã bỏ hoàn toàn thói quen viết 'suggest + O + to V' chưa?",
            "Mình nhớ 'make/let + O + V0' (không có 'to') và 'spend time + V-ing'?",
            "Mình nhớ sau giới từ ('of, by, in, look forward to') luôn dùng V-ing?",
        ],
        "quiz": [
            _q("easy", "Chọn đáp án đúng: 'I really enjoy _____ podcasts in the morning.'", ["A. listen", "B. to listen", "C. listening"], "C. listening", "'enjoy + V-ing'."),
            _q("easy", "Chọn đáp án đúng: 'Parents should encourage children _____ sports.'", ["A. play", "B. to play", "C. playing"], "B. to play", "'encourage + O + to V'."),
            _q("easy", "Chọn đáp án đúng: 'The rain made us _____ our picnic.'", ["A. cancel", "B. to cancel", "C. cancelling"], "A. cancel", "'make + O + V0'."),
            _q("medium", "Chọn câu ĐÚNG với 'suggest':", ["A. I suggest you to visit Hue.", "B. I suggest visiting Hue.", "C. I suggest to visit Hue."], "B. I suggest visiting Hue.", "'suggest + V-ing'."),
            _q("medium", "Điền động từ: 'Many people avoid _____ during rush hour.'", ["A. drive", "B. to drive", "C. driving"], "C. driving", "'avoid + V-ing'."),
            _q("medium", "Điền động từ: 'Students can improve their English by _____ every day.'", ["A. practise", "B. practising", "C. to practise"], "B. practising", "Sau giới từ 'by' luôn dùng V-ing."),
            _q("hard", "Chọn câu ĐÚNG nghĩa 'Tôi đã quen với việc dậy sớm':", ["A. I used to wake up early.", "B. I am used to waking up early.", "C. I am used to wake up early."], "B. I am used to waking up early.", "'be used to + V-ing' = đã quen với việc gì."),
            _q("hard", "Chọn câu ĐÚNG trong thư Task 1 General Training:", ["A. I look forward to receive your reply.", "B. I look forward to receiving your reply.", "C. I look forward receiving your reply."], "B. I look forward to receiving your reply.", "'look forward to + V-ing'."),
            _q("hard", "Chọn câu SAI ngữ pháp:", ["A. They decided to move to a bigger city.", "B. She spends two hours a day to read news.", "C. This app allows users to track their spending."], "B. She spends two hours a day to read news.", "Phải là 'spends two hours a day reading news'."),
        ],
        "production": [
            _p("fix", "Sửa lỗi động từ với 'suggest':", "The expert suggested the city to expand bus routes.", "The expert suggested expanding bus routes.", ["suggest", "expanding"], "Dùng 'suggested expanding' hoặc 'suggested that the city should expand'."),
            _p("fix", "Sửa lỗi với 'make' và 'spend':", "Too much noise makes me to lose focus, so I spend time to study in the library.", "Too much noise makes me lose focus, so I spend time studying in the library.", ["makes me lose", "studying"], "'make + O + V0' và 'spend time + V-ing'."),
            _p("rewrite", "Viết lại câu dùng 'encourage + O + to V':", "Governments should motivate citizens so that they use public transport.", "Governments should encourage citizens to use public transport.", ["encourage", "to use"], "Cấu trúc ngắn gọn: encourage citizens to use..."),
            _p("translate", "Dịch sang tiếng Anh (dùng 'avoid + V-ing'):", "Chúng ta nên tránh ăn đồ ăn nhanh quá thường xuyên.", "We should avoid eating fast food too often.", ["avoid eating"], "'avoid' luôn đi với V-ing."),
        ],
    },
    {
        "id": "gr-07",
        "code": "07",
        "stage": "Chặng 2 · Mở rộng & Mệnh đề (4.5→5.0)",
        "title": "Mệnh đề quan hệ (Xác định / Không xác định & Rút gọn cơ bản)",
        "short_title": "Mệnh đề quan hệ",
        "level": "Band 5.0–5.5",
        "goal_vi": "Dùng chuẩn 'who, which, that, where, whose', biết dùng ', which' nâng cấp câu Writing và hiểu mệnh đề quan hệ rút gọn (V-ing / V3) khi đọc Reading.",
        "opening_example": {
            "en": "Students who manage their time well usually achieve higher scores.",
            "vi": "Những học sinh biết quản lý thời gian tốt thường đạt điểm cao hơn.",
            "note_vi": "Mệnh đề 'who manage their time well' gộp 2 ý thành 1 câu phức gọn gàng.",
        },
        "summary_vi": (
            "Mệnh đề quan hệ giúp bạn ghi điểm Grammatical Range ngay lập tức ở Writing/Speaking, "
            "đồng thời là chìa khóa đọc hiểu câu dài trong IELTS Reading (nơi đề rất hay rút gọn bỏ 'who/which + be')."
        ),
        "main_structure": {
            "title": "Đại từ quan hệ & 2 quy tắc rút gọn sống còn",
            "pattern": "who (người) | which (vật/sự việc) | that (người/vật, KHÔNG dùng sau dấu phẩy)\nwhere (= in/at which — nơi chốn) | whose (+ Noun — sở hữu)\nRút gọn CHỦ ĐỘNG: students who study online → students studying online\nRút gọn BỊ ĐỘNG: products which are made locally → products made locally",
            "note_vi": "Tuyệt đối KHÔNG dùng 'that' sau dấu phẩy (sai: ', that causes...' → đúng: ', which causes...').",
        },
        "step_analysis": [
            {"step": "01", "title": "Xác định từ thay thế là Người, Vật, Nơi chốn hay Cả câu", "desc": "Người → who; Vật → which; Nơi chốn (+ S + V) → where; Cả mệnh đề trước → , which + V(số ít)."},
            {"step": "02", "title": "Kiểm tra xem có dấu phẩy không", "desc": "Có dấu phẩy (thông tin phụ hoặc nói về cả vế trước) → chỉ dùng who/which, CẤM dùng that."},
            {"step": "03", "title": "Nhận diện câu rút gọn trong Reading", "desc": "'The data collected in 2024 shows...' = 'The data WHICH WAS collected in 2024 shows...' (động từ chính là 'shows', không phải 'collected'!)."},
        ],
        "formulas": [
            {"label": "who / which (xác định)", "pattern": "N + who/which + V", "example": "People who live in rural areas often enjoy cleaner air.", "vi": "Người sống ở nông thôn thường tận hưởng không khí sạch hơn.", "note_vi": "Không dùng dấu phẩy vì cần để xác định nhóm người nào."},
            {"label": ", which + V (cả mệnh đề)", "pattern": "Clause 1, which + V(số ít)", "example": "Many workers sit all day, which leads to back pain.", "vi": "Nhiều nhân viên ngồi cả ngày, điều này dẫn tới đau lưng.", "note_vi": "Vũ khí ăn điểm số 1 ở Writing Task 2."},
            {"label": "where (nơi chốn)", "pattern": "Place + where + S + V", "example": "Da Lat is a peaceful city where tourists can relax.", "vi": "Đà Lạt là thành phố yên bình nơi du khách có thể thư giãn.", "note_vi": "Sau 'where' phải có đầy đủ S + V."},
            {"label": "Rút gọn V-ing / V3", "pattern": "N + V-ing (chủ động) | N + V3 (bị động)", "example": "Goods produced in local factories are often cheaper.", "vi": "Hàng hóa được sản xuất tại nhà máy địa phương thường rẻ hơn.", "note_vi": "'produced' là rút gọn của 'which are produced'."},
        ],
        "common_mistakes": [
            {"wrong": "He drives very fast, that is dangerous.", "right": "He drives very fast, which is dangerous.", "why_vi": "Không bao giờ dùng 'that' sau dấu phẩy."},
            {"wrong": "The city where has many museums is Hanoi.", "right": "The city which has many museums is Hanoi.", "why_vi": "Sau chỗ trống là động từ 'has' (thiếu chủ ngữ) → dùng 'which', không dùng 'where'."},
            {"wrong": "The book which I bought it yesterday is great.", "right": "The book which I bought yesterday is great.", "why_vi": "Không lặp lại đại từ 'it' vì 'which' đã thay thế nó rồi."},
        ],
        "checklist_vi": [
            "Mình nhớ KHÔNG dùng 'that' sau dấu phẩy và KHÔNG lặp lại 'it/them' cuối mệnh đề quan hệ?",
            "Mình phân biệt được 'where + S + V' với 'which + V' cho địa điểm?",
            "Khi đọc Reading, mình nhận ra 'the method used by scientists' là rút gọn bị động?",
        ],
        "quiz": [
            _q("easy", "Điền đại từ đúng: 'A teacher is a person _____ helps students learn.'", ["A. which", "B. who", "C. where"], "B. who", "Thay cho người ('a person') → 'who'."),
            _q("easy", "Điền đại từ đúng: 'This is the café _____ I usually study.'", ["A. which", "B. who", "C. where"], "C. where", "Nơi chốn + đầy đủ S+V ('I usually study') → 'where'."),
            _q("easy", "Điền đại từ đúng: 'I bought a laptop _____ has a long battery life.'", ["A. who", "B. which", "C. where"], "B. which", "Thay cho vật ('a laptop') → 'which'."),
            _q("medium", "Chọn câu ĐÚNG:", ["A. She missed the bus, that made her late.", "B. She missed the bus, which made her late.", "C. She missed the bus, what made her late."], "B. She missed the bus, which made her late.", "Thay cả mệnh đề trước sau dấu phẩy → ', which'."),
            _q("medium", "Điền đại từ đúng: 'Hanoi is a city _____ attracts millions of visitors.'", ["A. where", "B. which", "C. whose"], "B. which", "Ngay sau chỗ trống là động từ 'attracts' → cần chủ ngữ 'which'."),
            _q("medium", "Điền đại từ đúng: 'Students _____ parents read to them often love books.'", ["A. who", "B. whose", "C. which"], "B. whose", "Chỉ sở hữu ('parents' của 'Students') → 'whose'."),
            _q("hard", "Chọn dạng rút gọn ĐÚNG của: 'The cars which are parked outside belong to staff.'", ["A. The cars parking outside belong to staff.", "B. The cars parked outside belong to staff.", "C. The cars are parked outside belong to staff."], "B. The cars parked outside belong to staff.", "Nghĩa bị động ('which are parked') rút gọn thành V3 'parked'."),
            _q("hard", "Chọn dạng rút gọn ĐÚNG của: 'People who live near airports suffer from noise.'", ["A. People lived near airports suffer from noise.", "B. People living near airports suffer from noise.", "C. People live near airports suffer from noise."], "B. People living near airports suffer from noise.", "Nghĩa chủ động ('who live') rút gọn thành V-ing 'living'."),
            _q("hard", "Chọn câu KHÔNG có lỗi lặp đại từ:", ["A. The movie that we watched it last night was boring.", "B. The movie that we watched last night was boring.", "C. The movie which we watched them last night was boring."], "B. The movie that we watched last night was boring.", "Không lặp lại 'it/them' sau 'watched'."),
        ],
        "production": [
            _p("combine", "Ghép 2 câu bằng 'who':", "Workers work long hours. They often feel exhausted.", "Workers who work long hours often feel exhausted.", ["who work", "often feel"], "Đặt 'who work long hours' ngay sau 'Workers'."),
            _p("combine", "Ghép 2 câu bằng ', which':", "Factories release toxic smoke. This pollutes the air.", "Factories release toxic smoke, which pollutes the air.", ["which pollutes"], "Nhớ dấu phẩy trước 'which' và chia 'pollutes' số ít."),
            _p("rewrite", "Rút gọn mệnh đề quan hệ sau (bỏ 'which are'):", "Courses which are offered online are cheaper than traditional ones.", "Courses offered online are cheaper than traditional ones.", ["courses offered online"], "Bỏ 'which are', giữ nguyên phân từ bị động 'offered'."),
            _p("fix", "Sửa lỗi trong câu sau:", "The library where has over 50,000 books is closed today.", "The library which has over 50,000 books is closed today.", ["which has", "that has"], "Trước động từ 'has' dùng 'which/that', không dùng 'where'."),
        ],
    },
    {
        "id": "gr-08",
        "code": "08",
        "stage": "Chặng 2 · Mở rộng & Mệnh đề (4.5→5.0)",
        "title": "Mệnh đề trạng ngữ (Nguyên nhân · Nhượng bộ · Mục đích)",
        "short_title": "Mệnh đề trạng ngữ",
        "level": "Band 5.0–5.5",
        "goal_vi": "Phân biệt chính xác cặp 'Because / Because of', 'Although / Despite' và dùng chuẩn 'so that / in order to' để mở rộng ý Writing & Speaking.",
        "opening_example": {
            "en": "Although public transport is affordable, many commuters still drive cars in order to save time.",
            "vi": "Dù giao thông công cộng rẻ, nhiều người đi làm vẫn lái ô tô để tiết kiệm thời gian.",
            "note_vi": "Kết hợp mệnh đề nhượng bộ ('Although + S + V') + cụm mục đích ('in order to + V0').",
        },
        "summary_vi": (
            "Muốn câu văn từ Band 4.5 nhảy lên 5.5, bạn cần biết giải thích NGUYÊN NHÂN (because / because of / due to), "
            "NHƯỢNG BỘ (although / despite) và MỤC ĐÍCH (in order to / so that). Bẫy lớn nhất là nhầm giữa từ đi với "
            "MỆNH ĐỀ (S + V) và từ đi với CỤM DANH TỪ / V-ing."
        ),
        "main_structure": {
            "title": "Bảng đối chiếu Mệnh đề (S + V) vs Cụm danh từ (N / V-ing)",
            "pattern": "NGUYÊN NHÂN:  Because / Since + S + V   ↔   Because of / Due to + N / V-ing\nNHƯỢNG BỘ:    Although / Even though + S + V   ↔   Despite / In spite of + N / V-ing\nMỤC ĐÍCH:     so that + S + can/could + V0   ↔   in order to / to + V0",
            "note_vi": "Mẹo nhớ nhanh: Từ nào có giới từ ('of / to / Despite') → theo sau là Danh từ hoặc V-ing (không có S + V)!",
        },
        "step_analysis": [
            {"step": "01", "title": "Nhìn vế sau xem có Động từ chia thì không", "desc": "Có S + V (it rained) → dùng Because / Although. Chỉ có cụm danh từ (the heavy rain) → dùng Because of / Despite."},
            {"step": "02", "title": "Tuyệt đối KHÔNG viết 'Despite of'", "desc": "Chỉ có 'Despite + N' HOẶC 'In spite of + N' (không bao giờ trộn thành 'Despite of')."},
            {"step": "03", "title": "Dùng 'in order to' thay vì chỉ 'for' khi nói mục đích", "desc": "Viết 'I study English to/in order to get a good job' (không viết 'for get a good job')."},
        ],
        "formulas": [
            {"label": "Because of / Due to", "pattern": "Due to / Because of + Noun phrase", "example": "Many flights were delayed due to bad weather.", "vi": "Nhiều chuyến bay bị hoãn do thời tiết xấu.", "note_vi": "'Due to' trang trọng, rất đẹp cho Writing."},
            {"label": "Despite / In spite of", "pattern": "Despite + N / V-ing, S + V", "example": "Despite having a busy schedule, she exercises three times a week.", "vi": "Dù có lịch trình bận rộn, cô ấy vẫn tập thể dục 3 lần/tuần.", "note_vi": "Sau 'Despite' dùng V-ing khi cùng chủ ngữ."},
            {"label": "in order to + V0", "pattern": "S + V + in order to + V0", "example": "Cities build bike lanes in order to reduce air pollution.", "vi": "Các thành phố xây làn xe đạp để giảm ô nhiễm không khí.", "note_vi": "Gọn, rõ mục đích."},
            {"label": "so that + S + can/could", "pattern": "S + V + so that + S + can/could + V0", "example": "I take notes clearly so that I can review them easily.", "vi": "Tôi ghi chú rõ ràng để có thể ôn lại dễ dàng.", "note_vi": "Rất tự nhiên cho cả Speaking và Writing."},
        ],
        "common_mistakes": [
            {"wrong": "Despite of the high price, people still buy it.", "right": "Despite the high price, people still buy it.", "why_vi": "Không có 'Despite of' — chỉ dùng 'Despite' hoặc 'In spite of'."},
            {"wrong": "Because of it was raining, we stayed home.", "right": "Because it was raining, we stayed home.", "why_vi": "'it was raining' là mệnh đề S + V → dùng 'Because', bỏ 'of'."},
            {"wrong": "I study hard for pass the IELTS exam.", "right": "I study hard in order to pass the IELTS exam.", "why_vi": "Trước động từ nguyên mẫu chỉ mục đích dùng 'to / in order to', không dùng 'for'."},
        ],
        "checklist_vi": [
            "Mình phân biệt chắc cặp 'Because + S+V' vs 'Because of / Due to + N'?",
            "Mình chắc chắn không viết 'Despite of' hay 'Although ... but'?",
            "Mình biết dùng 'in order to + V0' và 'so that + S + can + V0' để diễn đạt mục đích?",
        ],
        "quiz": [
            _q("easy", "Chọn từ đúng: 'We arrived late _____ the traffic jam.'", ["A. because", "B. because of", "C. although"], "B. because of", "'the traffic jam' là cụm danh từ → 'because of'."),
            _q("easy", "Chọn từ đúng: '_____ he was tired, he finished his essay.'", ["A. Despite", "B. Because of", "C. Although"], "C. Although", "'he was tired' là mệnh đề S + V → 'Although'."),
            _q("easy", "Chọn từ đúng: 'She wakes up early _____ catch the first bus.'", ["A. in order to", "B. so that", "C. for"], "A. in order to", "Theo sau là động từ nguyên mẫu 'catch' → 'in order to'."),
            _q("medium", "Chọn câu ĐÚNG ngữ pháp:", ["A. Despite of the rain, the match continued.", "B. Despite the rain, the match continued.", "C. Despite it rained, the match continued."], "B. Despite the rain, the match continued.", "'Despite + Noun phrase' (không có 'of')."),
            _q("medium", "Điền từ nối: 'Schools offer free Wi-Fi _____ students can do research easily.'", ["A. in order to", "B. due to", "C. so that"], "C. so that", "Theo sau là mệnh đề 'students can do...' → 'so that'."),
            _q("medium", "Điền từ nối: 'Sales dropped sharply _____ the economic crisis.'", ["A. because", "B. due to", "C. although"], "B. due to", "'the economic crisis' là cụm danh từ → 'due to'."),
            _q("hard", "Cách chuyển ĐÚNG từ 'Although she lacked experience, she got the job.' sang 'Despite':", ["A. Despite lacking experience, she got the job.", "B. Despite she lacked experience, she got the job.", "C. Despite of lacking experience, she got the job."], "A. Despite lacking experience, she got the job.", "'Despite + V-ing' khi 2 vế cùng chủ ngữ."),
            _q("hard", "Chọn câu ĐÚNG cấu trúc 'so that':", ["A. I read English news daily so that improve my vocabulary.", "B. I read English news daily so that I can improve my vocabulary.", "C. I read English news daily so that improving my vocabulary."], "B. I read English news daily so that I can improve my vocabulary.", "Sau 'so that' luôn là S + can/could/will + V0."),
            _q("hard", "Chọn câu KHÔNG lỗi ngữ pháp:", ["A. Because of the cost of living is high, people save less.", "B. In spite of the high cost of living, people still move to cities.", "C. Although the high cost of living, people still move to cities."], "B. In spite of the high cost of living, people still move to cities.", "'In spite of + Noun phrase' hoàn toàn chính xác."),
        ],
        "production": [
            _p("rewrite", "Viết lại câu dùng 'Because of' (thay cho 'Because'):", "Many tourists cancelled their trips because the weather was terrible.", "Many tourists cancelled their trips because of the terrible weather.", ["because of", "weather"], "Đổi mệnh đề 'the weather was terrible' thành cụm danh từ 'the terrible weather'."),
            _p("rewrite", "Viết lại câu dùng 'Despite' (thay cho 'Although'):", "Although the course was expensive, many students enrolled.", "Despite the high cost of the course, many students enrolled.", ["despite"], "Có thể viết: 'Despite the expensive course, ...' hoặc 'Despite the high cost, ...'."),
            _p("combine", "Ghép 2 câu chỉ mục đích dùng 'in order to':", "Governments invest in parks. They want to improve residents' mental health.", "Governments invest in parks in order to improve residents' mental health.", ["in order to improve"], "Bỏ 'They want to', nối bằng 'in order to'."),
            _p("translate", "Dịch sang tiếng Anh (dùng 'so that'):", "Tôi lập thời gian biểu rõ ràng để tôi có thể cân bằng giữa học và nghỉ ngơi.", "I make a clear schedule so that I can balance study and rest.", ["so that", "can"], "Dùng 'so that I can + V0'."),
        ],
    },
]
