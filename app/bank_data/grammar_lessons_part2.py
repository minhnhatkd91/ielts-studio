"""Grammar Lessons 09–16: Stage 2B (Noun Clauses & Modals) & Stage 3 (IELTS-Specific Grammar) for IELTS 4.5 -> 5.5+."""

from __future__ import annotations

from typing import Any

from app.bank_data.grammar_lessons_part1 import _p, _q


GRAMMAR_PART_2: list[dict[str, Any]] = [
    {
        "id": "gr-09",
        "code": "09",
        "stage": "Chặng 2 · Mở rộng & Mệnh đề (4.5→5.0)",
        "title": "Mệnh đề danh ngữ (That... / What... / Whether...)",
        "short_title": "Mệnh đề danh ngữ",
        "level": "Band 5.0–5.5",
        "goal_vi": "Dùng mệnh đề danh ngữ để viết câu Mở bài, Câu chủ đề (Topic Sentence) và diễn đạt quan điểm tự nhiên trong Writing Task 2 & Speaking.",
        "opening_example": {
            "en": "It is undeniable that regular reading improves children's vocabulary.",
            "vi": "Không thể phủ nhận rằng việc đọc sách đều đặn giúp cải thiện vốn từ vựng của trẻ em.",
            "note_vi": "Mệnh đề 'that regular reading improves...' đóng vai trò như một danh từ trong cấu trúc 'It is + Adj + that...'.",
        },
        "summary_vi": (
            "Mệnh đề danh ngữ là cả một mệnh đề (S + V) đứng ở vị trí của một danh từ (làm chủ ngữ hoặc tân ngữ). "
            "Trong IELTS Writing Task 2, chỉ cần thành thạo 3 mẫu `It is clear that...`, `The main reason is that...`, và "
            "`What matters most is...` là câu văn đã tăng hẳn 1 bậc về sự mạch lạc và học thuật."
        ),
        "main_structure": {
            "title": "4 khung Mệnh đề danh ngữ cực dễ dùng",
            "pattern": "1. S + believe / argue / think + that + S + V\n2. It is + clear / important / true + that + S + V\n3. The main reason / advantage is that + S + V\n4. What + S + V + is (that) + ...  |  whether + S + V + or not",
            "note_vi": "Chú ý: Trong mệnh đề câu hỏi gián tiếp ('I don't know where he lives'), KHÔNG đảo trợ động từ lên trước chủ ngữ!",
        },
        "step_analysis": [
            {"step": "01", "title": "Tránh lỗi bỏ thiếu 'is' với 'The reason is that...'", "desc": "Luôn dùng 'The main reason is THAT + S + V' (không viết 'The reason is because...')."},
            {"step": "02", "title": "Giữ trật tự S + V sau từ để hỏi", "desc": "Đúng: 'how technology affects students' (KHÔNG viết 'how does technology affect students')."},
            {"step": "03", "title": "Dùng 'whether' để bàn 2 mặt trong Task 2", "desc": "'Whether students should wear uniforms or not is a common debate.'"},
        ],
        "formulas": [
            {"label": "Nêu quan điểm (Task 2)", "pattern": "Many people believe that + S + V", "example": "Many people believe that university tuition should be free.", "vi": "Nhiều người tin rằng học phí đại học nên miễn phí.", "note_vi": "Mở bài Task 2 an toàn, chuẩn mực."},
            {"label": "Giải thích lý do (Body)", "pattern": "The primary reason is that + S + V", "example": "The primary reason is that cars produce harmful emissions.", "vi": "Lý do chính là ô tô thải ra khí độc hại.", "note_vi": "Thay cho lối lặp 'Because...' ở đầu câu."},
            {"label": "Nhấn mạnh với What...", "pattern": "What + S + V + is + N / that...", "example": "What worries parents most is excessive screen time.", "vi": "Điều khiến phụ huynh lo nhất là thời gian dùng màn hình quá mức.", "note_vi": "Chủ ngữ 'What...' luôn chia động từ số ít ('is')."},
            {"label": "Câu gián tiếp không đảo ngữ", "pattern": "S + V + how / why / whether + S + V", "example": "This essay will discuss how remote work affects productivity.", "vi": "Bài viết này sẽ thảo luận cách làm việc từ xa ảnh hưởng năng suất.", "note_vi": "Không dùng 'does remote work affect'."},
        ],
        "common_mistakes": [
            {"wrong": "The main reason is because traffic is heavy.", "right": "The main reason is that traffic is heavy.", "why_vi": "Đã có 'reason' thì không dùng 'because' — dùng 'is that'."},
            {"wrong": "I want to know what does this word mean.", "right": "I want to know what this word means.", "why_vi": "Trong mệnh đề danh ngữ gián tiếp, giữ nguyên trật tự S + V."},
            {"wrong": "What students need are more practical skills.", "right": "What students need is more practical skills.", "why_vi": "Mệnh đề 'What...' làm chủ ngữ thường chia số ít 'is' (an toàn nhất ở mức 5.5)."},
        ],
        "checklist_vi": [
            "Mình đã bỏ lỗi 'The reason is because...' và đổi sang 'The reason is that...'?",
            "Mình nhớ không đảo trợ động từ (do/does/did) trong mệnh đề 'how / why / what + S + V'?",
            "Mình dùng được cấu trúc 'It is clear that...' và 'What matters is...' vào Writing Task 2?",
        ],
        "quiz": [
            _q("easy", "Chọn câu ĐÚNG:", ["A. The main reason is because housing is expensive.", "B. The main reason is that housing is expensive.", "C. The main reason that housing is expensive."], "B. The main reason is that housing is expensive.", "Cấu trúc chuẩn: 'The main reason is that + S + V'."),
            _q("easy", "Hoàn thành câu: 'Many experts argue _____ exercise reduces stress.'", ["A. what", "B. that", "C. which"], "B. that", "Sau 'argue / believe / think' nối mệnh đề dùng 'that'."),
            _q("easy", "Chọn câu gián tiếp ĐÚNG:", ["A. Do you know where is the library?", "B. Do you know where the library is?", "C. Do you know where does the library?"], "B. Do you know where the library is?", "Trật tự mệnh đề danh ngữ luôn là S + V ('the library is')."),
            _q("medium", "Điền từ đúng: '_____ matters most is staying consistent every day.'", ["A. That", "B. What", "C. Which"], "B. What", "'What matters most' = Điều quan trọng nhất."),
            _q("medium", "Chọn câu ĐÚNG cho mở bài Writing Task 2:", ["A. This essay will examine how does social media impact youth.", "B. This essay will examine how social media impacts youth.", "C. This essay will examine that social media impacts youth."], "B. This essay will examine how social media impacts youth.", "Không đảo 'does' trong mệnh đề danh ngữ 'how + S + V'."),
            _q("medium", "Điền từ nối 2 mặt: 'People debate _____ homework helps young children or not.'", ["A. that", "B. whether", "C. what"], "B. whether", "Cặp chuẩn 'whether ... or not'."),
            _q("hard", "Chọn câu KHÔNG lỗi ngữ pháp:", ["A. It is obvious that public transport reduces traffic jams.", "B. That public transport reduces traffic jams are obvious.", "C. It obvious that public transport reduces traffic jams."], "A. It is obvious that public transport reduces traffic jams.", "'It is + Adj + that + S + V' chuẩn mực, không thiếu 'is'."),
            _q("hard", "Sửa câu lỗi: 'I am not sure why did he leave the company.'", ["A. why he left the company", "B. why he did leave the company", "C. why left he the company"], "A. why he left the company", "Bỏ 'did', chia động từ 'left' bình thường sau chủ ngữ 'he'."),
            _q("hard", "Hoàn thành câu nhấn mạnh: '_____ many graduates lack _____ practical work experience.'", ["A. What / is", "B. That / are", "C. Which / is"], "A. What / is", "'What many graduates lack is + Noun' — cực ăn điểm Task 2."),
        ],
        "production": [
            _p("fix", "Sửa lỗi mệnh đề danh ngữ trong câu sau:", "The main reason people move to cities is because there are more jobs.", "The main reason people move to cities is that there are more jobs.", ["is that"], "Đổi 'is because' thành 'is that'."),
            _p("fix", "Sửa lỗi trật tự từ trong mệnh đề gián tiếp:", "Parents should pay attention to what do their children watch online.", "Parents should pay attention to what their children watch online.", ["what their children watch"], "Bỏ trợ động từ 'do', giữ trật tự S + V."),
            _p("rewrite", "Viết lại câu bắt đầu bằng 'It is undeniable that...':", "Regular physical exercise clearly benefits mental health.", "It is undeniable that regular physical exercise benefits mental health.", ["it is undeniable that"], "Đặt mệnh đề đầy đủ sau 'It is undeniable that'."),
            _p("translate", "Dịch sang tiếng Anh (dùng 'What ... is ...'):", "Điều sinh viên cần nhất là kỹ năng giao tiếp thực tế.", "What students need most is practical communication skills.", ["what students need", "is"], "Dùng cấu trúc nhấn mạnh 'What students need most is...'."),
        ],
    },
    {
        "id": "gr-10",
        "code": "10",
        "stage": "Chặng 2 · Mở rộng & Mệnh đề (4.5→5.0)",
        "title": "Động từ khuyết thiếu (Modals & Hedging trong Writing Task 2)",
        "short_title": "Động từ khuyết thiếu",
        "level": "Band 5.0–5.5",
        "goal_vi": "Dùng chuẩn 'can, could, may, might, should, must, have to, tend to' để đề xuất giải pháp và giảm độ tuyệt đối hóa (Hedging) trong bài luận.",
        "opening_example": {
            "en": "Excessive screen time may lead to poor sleep, so parents should set clear daily limits.",
            "vi": "Thời gian dùng màn hình quá mức có thể dẫn đến ngủ kém, nên phụ huynh nên đặt giới hạn rõ hàng ngày.",
            "note_vi": "Dùng 'may' (khách quan hơn 'will') và 'should' (đề xuất giải pháp lịch sự).",
        },
        "summary_vi": (
            "Bài Writing Band 4.5–5.0 hay viết kiểu khẳng định tuyệt đối như 'Video games make all children violent' "
            "(nghe cực đoan, dễ bị trừ điểm Task Response). Biết dùng Động từ khuyết thiếu (`can, may, might, should`) "
            "và cụm giảm nhẹ (`tend to, is likely to`) sẽ giúp lập luận học thuật và thuyết phục hơn hẳn."
        ),
        "main_structure": {
            "title": "Quy tắc chia & Chức năng 4 nhóm Modals cốt lõi",
            "pattern": "CẤU TRÚC CHUNG:  S + Modal (can/could/may/might/should/must) + V0 (KHÔNG 'to', KHÔNG '-s', KHÔNG '-ed')\n1. Giảm độ tuyệt đối (Hedging): may / might / can / could / tend to + V0\n2. Đề xuất giải pháp (Task 2): should / ought to / need to + V0\n3. Nghĩa vụ / Cấm đoán: must / have to + V0  |  must not (cấm) vs don't have to (không cần)\n4. Dự đoán có căn cứ: is/are likely to + V0",
            "note_vi": "Đặc biệt phân biệt: 'mustn't' = CẤM làm; 'don't have to' = KHÔNG CẦN thiết phải làm (khác nghĩa hoàn toàn!).",
        },
        "step_analysis": [
            {"step": "01", "title": "Sau Modal luôn là V nguyên mẫu (V0)", "desc": "Không viết 'can to improve', 'should improves', hay 'might caused'."},
            {"step": "02", "title": "Thay câu khẳng định gắt bằng 'can / may / tend to'", "desc": "Thay 'Phones ruin health' → 'Overusing phones may harm teenagers' health.'"},
            {"step": "03", "title": "Dùng 'should + be + V3' cho giải pháp bị động", "desc": "'Public parks should be protected' nghe rất gọn và tự nhiên ở Task 2."},
        ],
        "formulas": [
            {"label": "Giảm tuyệt đối (Hedging)", "pattern": "S + may / might / can + V0", "example": "Studying abroad can help students become more independent.", "vi": "Du học có thể giúp sinh viên trở nên tự lập hơn.", "note_vi": "Khách quan, chuẩn học thuật IELTS."},
            {"label": "Đề xuất giải pháp", "pattern": "Governments / Schools should + V0", "example": "Governments should invest more money in renewable energy.", "vi": "Chính phủ nên đầu tư thêm tiền vào năng lượng tái tạo.", "note_vi": "Câu chủ đề đoạn Giải pháp Task 2."},
            {"label": "Xu hướng (tend to)", "pattern": "S + tend(s) to + V0", "example": "Older people tend to prefer reading printed newspapers.", "vi": "Người lớn tuổi có xu hướng thích đọc báo giấy hơn.", "note_vi": "Tránh nói 'All old people read...'."},
            {"label": "mustn't vs don't have to", "pattern": "mustn't (cấm) | don't have to (không bắt buộc)", "example": "Visitors do not have to pay for admission on Sundays.", "vi": "Khách tham quan không cần trả vé vào cửa vào Chủ nhật.", "note_vi": "Hay xuất hiện làm bẫy True/False/Not Given trong Reading!"},
        ],
        "common_mistakes": [
            {"wrong": "Schools should to teach financial skills.", "right": "Schools should teach financial skills.", "why_vi": "Sau 'should' là V0, không có 'to'."},
            {"wrong": "This policy can reduces traffic jams.", "right": "This policy can reduce traffic jams.", "why_vi": "Sau 'can' không chia '-s' ở động từ chính."},
            {"wrong": "Students mustn't wear uniforms on Fridays (ý: không bắt buộc).", "right": "Students do not have to wear uniforms on Fridays.", "why_vi": "'mustn't' nghĩa là bị CẤM; 'don't have to' mới là không bắt buộc."},
        ],
        "checklist_vi": [
            "Mình luôn kiểm tra động từ sau can/should/may/must ở dạng nguyên mẫu V0?",
            "Mình biết dùng 'may / might / tend to / is likely to' để tránh viết câu tuyệt đối hóa trong Task 2?",
            "Mình phân biệt chắc nghĩa của 'mustn't' (cấm) và 'don't have to' (không cần) khi làm Reading?",
        ],
        "quiz": [
            _q("easy", "Chọn câu ĐÚNG:", ["A. Exercise can helps reduce stress.", "B. Exercise can help reduce stress.", "C. Exercise can to help reduce stress."], "B. Exercise can help reduce stress.", "Sau 'can' là động từ nguyên mẫu V0 ('help')."),
            _q("easy", "Chọn từ phù hợp để đề xuất giải pháp: 'Cities _____ build safer cycling lanes.'", ["A. should", "B. might not", "C. used"], "A. should", "Đề xuất giải pháp lịch sự → 'should'."),
            _q("easy", "Chọn câu có nghĩa 'Bạn không cần mang theo laptop':", ["A. You mustn't bring a laptop.", "B. You don't have to bring a laptop.", "C. You shouldn't to bring a laptop."], "B. You don't have to bring a laptop.", "'don't have to' = không bắt buộc."),
            _q("medium", "Câu nào viết theo kiểu học thuật (Hedging) TỐT NHẤT cho Writing Task 2?", ["A. Fast food always kills everyone who eats it.", "B. Eating too much fast food can increase the risk of obesity.", "C. Fast food must make all people fat."], "B. Eating too much fast food can increase the risk of obesity.", "Dùng 'can increase the risk of' khách quan, chính xác."),
            _q("medium", "Điền cụm từ phù hợp: 'Young workers _____ change jobs more often than older generations.'", ["A. tend to", "B. must to", "C. can to"], "A. tend to", "'tend to + V0' = có xu hướng làm gì."),
            _q("medium", "Chọn dạng bị động ĐÚNG với Modal: 'Plastic bags _____ to protect marine life.'", ["A. should ban", "B. should be banned", "C. should been banned"], "B. should be banned", "Modal bị động: 'should + be + V3'."),
            _q("hard", "Trong Reading: 'Members are not required to book in advance.' Câu nào đồng nghĩa ĐÚNG?", ["A. Members must not book in advance.", "B. Members do not have to book in advance.", "C. Members cannot book in advance."], "B. Members do not have to book in advance.", "'not required to' = 'do not have to' (bẫy TFNG rất kinh điển!)."),
            _q("hard", "Chọn câu ĐÚNG cấu trúc 'be likely to':", ["A. Housing prices are likely to rise next year.", "B. Housing prices are likely rising next year.", "C. Housing prices likely to rise next year."], "A. Housing prices are likely to rise next year.", "'be likely to + V0' cần đủ động từ 'be'."),
            _q("hard", "Sửa lỗi trong câu: 'Strict laws may stops people from littering.'", ["A. Đổi 'stops' → 'stop'", "B. Đổi 'may' → 'must'", "C. Đổi 'from littering' → 'to litter'"], "A. Đổi 'stops' → 'stop'", "Sau 'may' luôn là nguyên mẫu 'stop'."),
        ],
        "production": [
            _p("fix", "Sửa lỗi động từ khuyết thiếu:", "Parents should to spend more time with their children so they can learns good habits.", "Parents should spend more time with their children so they can learn good habits.", ["should spend", "can learn"], "Bỏ 'to' sau 'should' và bỏ '-s' ở 'learn'."),
            _p("rewrite", "Giảm độ tuyệt đối hóa câu sau bằng 'may' hoặc 'tend to':", "Social media causes depression in all teenagers.", "Excessive use of social media may cause stress or anxiety in some teenagers.", ["may", "tend to"], "Dùng 'may / might / can' thay vì khẳng định tuyệt đối."),
            _p("rewrite", "Viết lại thành câu bị động dùng 'should be + V3':", "The government should reduce ticket prices for students.", "Ticket prices for students should be reduced by the government.", ["should be reduced"], "Cấu trúc: O + should be + V3."),
            _p("translate", "Dịch sang tiếng Anh (dùng 'tend to'):", "Người trẻ ngày nay có xu hướng mua sắm trực tuyến thay vì đến cửa hàng.", "Young people today tend to shop online instead of going to stores.", ["tend to"], "Dùng 'tend to + V0' và 'instead of + V-ing'."),
        ],
    },
    {
        "id": "gr-11",
        "code": "11",
        "stage": "Chặng 3 · Ngữ pháp chuyên IELTS (5.0→5.5+)",
        "title": "Câu bị động (Passive Voice — Sống còn cho Reading & Task 1)",
        "short_title": "Câu bị động (Passive)",
        "level": "Band 5.0–5.5",
        "goal_vi": "Chia chuẩn Bị động ở Hiện tại đơn, Quá khứ đơn, Hiện tại hoàn thành & Modal để mô tả quy trình (Process), bản đồ (Map) và viết câu khách quan.",
        "opening_example": {
            "en": "Fresh coffee beans are picked by hand, dried in the sun, and then roasted in a factory.",
            "vi": "Hạt cà phê tươi được hái bằng tay, phơi dưới nắng, rồi được rang tại nhà máy.",
            "note_vi": "Chuỗi động từ bị động 'are picked, dried, and roasted' là khung chuẩn của Writing Task 1 Process.",
        },
        "summary_vi": (
            "Không nắm chắc Câu bị động, bạn sẽ rất dễ hiểu ngược chủ thể trong IELTS Reading và lúng túng hoàn toàn "
            "khi gặp Writing Task 1 dạng Quy trình (Process) hoặc Bản đồ (Map — 'was replaced by / has been built')."
        ),
        "main_structure": {
            "title": "Công thức Bị động ở 4 thì dùng nhiều nhất",
            "pattern": "CÔNG THỨC GỐC:  be (chia theo thì & chủ ngữ) + V3/ed\n• Hiện tại đơn (Process / Sự thật):   is / are + V3        (Paper is recycled.)\n• Quá khứ đơn (Lịch sử / Map cũ):     was / were + V3      (A bridge was built in 2010.)\n• Hiện tại hoàn thành (Thay đổi):     has / have been + V3 (The park has been expanded.)\n• Động từ khuyết thiếu (Giải pháp):   can / should be + V3 (Laws should be enforced.)",
            "note_vi": "CHÚ Ý: Các nội động từ như 'increase, decrease, happen, occur, rise, fall, exist' KHÔNG BAO GIỜ chia bị động!",
        },
        "step_analysis": [
            {"step": "01", "title": "Hỏi xem Chủ ngữ TỰ LÀM hay BỊ LÀM", "desc": "'The bridge' không tự xây được → Bị động ('was built'). 'Sales' tự tăng → Chủ động ('increased', KHÔNG viết 'was increased')."},
            {"step": "02", "title": "Luôn đủ 2 mảnh: BE + V3/ed", "desc": "Rất hay bị quên 'be' (sai: 'The school built in 1990') hoặc quên chuyển sang V3 (sai: 'is build')."},
            {"step": "03", "title": "Dùng cho Task 1 Bản đồ & Quy trình", "desc": "Thuộc bộ động từ Map: was demolished, was replaced by, was converted into, has been constructed."},
        ],
        "formulas": [
            {"label": "Task 1 Quy trình (Process)", "pattern": "is / are + V3/ed", "example": "After the plastic bottles are sorted, they are washed and crushed.", "vi": "Sau khi chai nhựa được phân loại, chúng được rửa sạch và nghiền nhỏ.", "note_vi": "Luôn dùng Bị động hiện tại đơn cho quy trình sản xuất."},
            {"label": "Task 1 Bản đồ (Map quá khứ)", "pattern": "was / were + V3/ed", "example": "In 2015, the old factory was demolished and replaced by a shopping centre.", "vi": "Năm 2015, nhà máy cũ bị phá bỏ và thay bằng trung tâm thương mại.", "note_vi": "Gọn, cực chuẩn mô tả thay đổi bản đồ."},
            {"label": "Task 2 khách quan", "pattern": "It is widely believed that...", "example": "It is widely believed that early education shapes a child's future.", "vi": "Người ta tin rộng rãi rằng giáo dục sớm định hình tương lai trẻ.", "note_vi": "Giọng văn khách quan thay cho 'I think' quá nhiều."},
            {"label": "Tránh bẫy nội động từ", "pattern": "rise / fall / happen (LUÔN CHỦ ĐỘNG)", "example": "An accident happened near the station yesterday.", "vi": "Một vụ tai nạn đã xảy ra gần nhà ga hôm qua.", "note_vi": "KHÔNG viết 'was happened' hay 'was risen'."},
        ],
        "common_mistakes": [
            {"wrong": "The number of visitors was increased in 2024.", "right": "The number of visitors increased in 2024.", "why_vi": "'increase/rise/fall' mô tả xu hướng số liệu dùng CHỦ ĐỘNG."},
            {"wrong": "Many trees cut down every year.", "right": "Many trees are cut down every year.", "why_vi": "Thiếu động từ 'be' ('are') trong câu bị động."},
            {"wrong": "A new library has built in the town centre.", "right": "A new library has been built in the town centre.", "why_vi": "Bị động Hiện tại hoàn thành bắt buộc có 'been' ('has been built')."},
        ],
        "checklist_vi": [
            "Mình kiểm tra đủ cả 2 thành phần 'be + V3/ed' khi viết câu bị động?",
            "Mình nhớ KHÔNG chia bị động với 'happen, occur, rise, fall, increase, decrease'?",
            "Mình nắm được cách viết bị động cho Process ('are sorted') và Map ('was replaced by')?",
        ],
        "quiz": [
            _q("easy", "Chọn dạng bị động đúng: 'English _____ in many countries around the world.'", ["A. speaks", "B. is spoken", "C. is speaking"], "B. is spoken", "Tiếng Anh được nói → Hiện tại đơn bị động 'is spoken'."),
            _q("easy", "Chọn dạng bị động đúng: 'The museum _____ in 1995.'", ["A. built", "B. was built", "C. has built"], "B. was built", "Mốc quá khứ 'in 1995' + bị động → 'was built'."),
            _q("easy", "Chọn câu ĐÚNG cho số liệu Task 1:", ["A. Car sales were rose sharply in 2020.", "B. Car sales rose sharply in 2020.", "C. Car sales was risen sharply in 2020."], "B. Car sales rose sharply in 2020.", "'rise' là nội động từ, không chia bị động."),
            _q("medium", "Hoàn thành câu quy trình (Process): 'First, the raw glass _____ into small pieces.'", ["A. breaks", "B. is broken", "C. was breaking"], "B. is broken", "Quy trình hiện tại đơn bị động → 'is broken'."),
            _q("medium", "Hoàn thành câu Bản đồ: 'Since 2010, two new schools _____ in this area.'", ["A. have built", "B. have been built", "C. were building"], "B. have been built", "'Since 2010' + bị động → Hiện tại hoàn thành bị động 'have been built'."),
            _q("medium", "Chọn câu KHÔNG sai bị động:", ["A. The problem was happened last week.", "B. The problem happened last week.", "C. The problem is happened last week."], "B. The problem happened last week.", "'happen' tuyệt đối không chia bị động."),
            _q("hard", "Chọn câu mô tả Bản đồ tự nhiên nhất:", ["A. The farmland was converted into a residential area.", "B. The farmland converted into a residential area.", "C. The farmland has convert into a residential area."], "A. The farmland was converted into a residential area.", "'be converted into' = được chuyển đổi thành."),
            _q("hard", "Điền dạng đúng: 'More funding should _____ to rural hospitals.'", ["A. allocate", "B. be allocated", "C. been allocated"], "B. be allocated", "Modal bị động: 'should be + V3'."),
            _q("hard", "Câu nào dùng bị động SAI:", ["A. Recycled paper is used to make notebooks.", "B. Air pollution has been reduced significantly.", "C. The population of the town was grown by 20%."], "C. The population of the town was grown by 20%.", "Dân số tăng dùng chủ động: 'grew by 20%'."),
        ],
        "production": [
            _p("rewrite", "Chuyển câu sau sang Bị động (bắt đầu bằng 'Plastic waste...'):", "Factories recycle plastic waste into new bottles.", "Plastic waste is recycled into new bottles by factories.", ["is recycled"], "Hiện tại đơn bị động: 'Plastic waste is recycled...'."),
            _p("rewrite", "Chuyển sang Bị động quá khứ (mô tả Bản đồ, bắt đầu bằng 'The old cinema...'):", "The city council demolished the old cinema in 2018.", "The old cinema was demolished in 2018.", ["was demolished"], "Quá khứ đơn bị động: 'was demolished'."),
            _p("fix", "Sửa lỗi dùng sai bị động trong câu Task 1:", "Between 2015 and 2024, online sales were increased from 20% to 55%.", "Between 2015 and 2024, online sales increased from 20% to 55%.", ["online sales increased"], "Bỏ 'were', dùng chủ động 'increased'."),
            _p("translate", "Dịch sang tiếng Anh (dùng bị động Hiện tại hoàn thành):", "Một tuyến tàu điện ngầm mới đã được xây dựng trong thành phố.", "A new metro line has been built in the city.", ["has been built", "has been constructed"], "Cấu trúc: has been + V3."),
        ],
    },
    {
        "id": "gr-12",
        "code": "12",
        "stage": "Chặng 3 · Ngữ pháp chuyên IELTS (5.0→5.5+)",
        "title": "Cấu trúc So sánh & Số liệu (Xương sống Writing Task 1)",
        "short_title": "So sánh & Số liệu Task 1",
        "level": "Band 5.0–5.5",
        "goal_vi": "Dùng thành thạo so sánh hơn/nhất, so sánh bằng, gấp đôi/gấp ba và đối chiếu 2 đối tượng với 'whereas / while / compared to'.",
        "opening_example": {
            "en": "In 2024, housing accounted for 34% of spending in Country A, whereas the figure for Country B was only 22%.",
            "vi": "Năm 2024, nhà ở chiếm 34% chi tiêu ở Nước A, trong khi con số của Nước B chỉ là 22%.",
            "note_vi": "Kết hợp động từ tỷ lệ ('accounted for') + đối chiếu bằng 'whereas' + tránh lặp từ bằng 'the figure for'.",
        },
        "summary_vi": (
            "Đề Writing Task 1 luôn yêu cầu '...and make comparisons where relevant'. Nếu bạn chỉ liệt kê số liệu từng dòng "
            "mà không có cấu trúc so sánh (hơn, nhất, gấp đôi, trong khi đó...), điểm Task Achievement & Grammar rất khó vượt 5.0."
        ),
        "main_structure": {
            "title": "5 mẫu câu So sánh bắt buộc cho Writing Task 1",
            "pattern": "1. Hơn / Nhất:       higher / more popular than  |  the highest / the most popular\n2. Nhấn mức độ:      much / significantly / slightly + higher than\n3. Gấp đôi / Gấp ba: twice as high as  |  three times as many ... as\n4. Đối chiếu 2 vế:   Clause 1, while / whereas + Clause 2\n5. So sánh cụm:      compared to / in comparison with + Noun / Figure",
            "note_vi": "Cấm viết 'more higher' hoặc 'more cheaper' — tính từ ngắn chỉ thêm '-er', không kèm 'more'!",
        },
        "step_analysis": [
            {"step": "01", "title": "Thêm trạng từ đo độ chênh lệch trước so sánh hơn", "desc": "Chênh lớn → 'much / significantly higher'. Chênh nhỏ → 'slightly higher'."},
            {"step": "02", "title": "Dùng 'twice as high as' khi thấy số liệu gấp ~2 lần", "desc": "40% so với 20% → 'twice as high as' (ăn điểm cực mạnh ở Task 1!)."},
            {"step": "03", "title": "Tránh lặp chủ ngữ bằng 'the figure for / that of'", "desc": "Thay vì lặp 'the percentage of car users in...', dùng 'the figure for Bus'."},
        ],
        "formulas": [
            {"label": "Nhấn mạnh mức độ", "pattern": "much / slightly + Adj-er / more Adj + than", "example": "Public buses were much cheaper than private cars.", "vi": "Xe buýt công cộng rẻ hơn nhiều so với ô tô cá nhân.", "note_vi": "Không dùng 'very cheaper' — dùng 'much cheaper'."},
            {"label": "So sánh gấp lần", "pattern": "twice / three times as + Adj + as", "example": "The number of female graduates in arts was nearly twice as high as that of males.", "vi": "Số nữ tốt nghiệp ngành nghệ thuật cao gần gấp đôi nam giới.", "note_vi": "Không viết 'twice higher than' ở văn viết chuẩn — dùng 'twice as high as'."},
            {"label": "Đối chiếu với whereas/while", "pattern": "Clause 1, whereas / while + Clause 2", "example": "Recycling rose to 47%, whereas landfill use fell to 22%.", "vi": "Tái chế tăng lên 47%, trong khi chôn lấp giảm xuống 22%.", "note_vi": "1 câu gộp gọn cả 2 xu hướng trái ngược."},
            {"label": "So sánh kép (Task 2)", "pattern": "The + so sánh hơn + S + V, the + so sánh hơn + S + V", "example": "The more people use public transport, the less polluted the air becomes.", "vi": "Càng nhiều người dùng giao thông công cộng, không khí càng ít ô nhiễm.", "note_vi": "Mẫu câu cộng điểm Grammar ở cả Speaking & Writing."},
        ],
        "common_mistakes": [
            {"wrong": "Living in London is more expensive compared Hanoi.", "right": "Living in London is more expensive than living in Hanoi.", "why_vi": "So sánh hơn đi với 'than'; nếu dùng 'compared' phải có 'to' ('compared to Hanoi')."},
            {"wrong": "Metro usage was very higher than bus usage.", "right": "Metro usage was much higher than bus usage.", "why_vi": "Không dùng 'very' trước so sánh hơn — dùng 'much / far / significantly'."},
            {"wrong": "This phone is more cheaper than that one.", "right": "This phone is cheaper than that one.", "why_vi": "Không dùng kép 'more' + đuôi '-er'."},
        ],
        "checklist_vi": [
            "Mình dùng 'much / slightly + higher' thay vì 'very higher'?",
            "Mình biết ghép 2 số liệu đối lập thành 1 câu bằng ', whereas' hoặc ', while'?",
            "Mình viết đúng 'twice as high as' và không bị lỗi 'more cheaper'?",
        ],
        "quiz": [
            _q("easy", "Chọn câu so sánh ĐÚNG:", ["A. Train tickets are more cheaper than flights.", "B. Train tickets are cheaper than flights.", "C. Train tickets are cheapest than flights."], "B. Train tickets are cheaper than flights.", "Tính từ ngắn chỉ thêm '-er' + 'than'."),
            _q("easy", "Điền từ nhấn mạnh đúng: 'Rent in Tokyo is _____ higher than in small towns.'", ["A. very", "B. much", "C. more"], "B. much", "Trước so sánh hơn dùng 'much / far / significantly'."),
            _q("easy", "Điền từ đối chiếu: 'Car use fell to 31%, _____ metro use doubled to 28%.'", ["A. whereas", "B. because", "C. despite"], "A. whereas", "Đối chiếu 2 xu hướng trái ngược → 'whereas / while'."),
            _q("medium", "Cách viết chuẩn cho '60% gấp đôi 30%':", ["A. twice as high as", "B. two times more high than", "C. double higher than"], "A. twice as high as", "Cấu trúc chuẩn: 'twice as + Adj + as'."),
            _q("medium", "Hoàn thành câu: 'Healthcare had _____ number of female graduates.'", ["A. higher", "B. the highest", "C. most high"], "B. the highest", "So sánh nhất với tính từ ngắn: 'the highest'."),
            _q("medium", "Điền từ nối đúng: '_____ to 2010, international student numbers rose sharply in 2024.'", ["A. Comparing", "B. Compared", "C. Compare"], "B. Compared", "Cụm chuẩn đầu câu Task 1: 'Compared to / Compared with + năm'."),
            _q("hard", "Hoàn thành câu so sánh kép: 'The more you practise speaking, _____ you become.'", ["A. the more confident", "B. more confident", "C. the most confident"], "A. the more confident", "Cấu trúc: 'The + comparative..., the + comparative...'."),
            _q("hard", "Chọn câu tránh lặp từ HAY NHẤT ở Task 1:", ["A. Coffee output in Brazil was higher than Vietnam.", "B. Coffee output in Brazil was higher than that of Vietnam.", "C. Coffee output in Brazil was higher than Vietnam output is."], "B. Coffee output in Brazil was higher than that of Vietnam.", "Phải so sánh 'output' với 'that (= output) of Vietnam', không so sánh output với cả đất nước!"),
            _q("hard", "Chọn câu SAI ngữ pháp so sánh:", ["A. Cycling was slightly less popular than taking the bus.", "B. Online sales were significantly more popular in 2025.", "C. Walking was the least popular mode than driving."], "C. Walking was the least popular mode than driving.", "So sánh nhất ('the least') không đi với 'than'."),
        ],
        "production": [
            _p("fix", "Sửa 2 lỗi so sánh trong câu sau:", "In 2024, housing cost was very higher than food, whereas education was more cheaper.", "In 2024, housing cost was much higher than food, whereas education was cheaper.", ["much higher", "cheaper"], "Đổi 'very higher' → 'much higher' và 'more cheaper' → 'cheaper'."),
            _p("combine", "Ghép 2 số liệu thành 1 câu đối chiếu dùng ', whereas':", "In 2025, 31% of commuters used private cars. Only 6% walked to work.", "In 2025, 31% of commuters used private cars, whereas only 6% walked to work.", ["whereas", "6%"], "Dùng dấu phẩy + 'whereas' để gộp 2 vế."),
            _p("rewrite", "Viết lại câu dùng cấu trúc 'twice as high as':", "Museum visitors in April were 26 thousand, and in July they were 52 thousand.", "The number of museum visitors in July was twice as high as that in April.", ["twice as high as"], "Cấu trúc: twice as high as + đối tượng so sánh."),
            _p("translate", "Dịch sang tiếng Anh (dùng 'Compared to 2010'):", "So với năm 2010, tỷ lệ tái chế vào năm 2024 cao hơn đáng kể.", "Compared to 2010, the recycling rate in 2024 was significantly higher.", ["compared to 2010", "higher"], "Dùng 'Compared to 2010, ... was significantly/much higher'."),
        ],
    },
    {
        "id": "gr-13",
        "code": "13",
        "stage": "Chặng 3 · Ngữ pháp chuyên IELTS (5.0→5.5+)",
        "title": "Câu điều kiện (Loại 1–2–3 & Unless)",
        "short_title": "Câu điều kiện (If / Unless)",
        "level": "Band 5.0–5.5",
        "goal_vi": "Dùng chuẩn Câu điều kiện loại 1 (dự đoán kết quả giải pháp), loại 2 (giả định hiện tại) và nhận diện loại 3 (tiếc nuối quá khứ) mà không nhầm thì.",
        "opening_example": {
            "en": "If cities invest in better public transport, fewer residents will rely on private cars.",
            "vi": "Nếu các thành phố đầu tư vào giao thông công cộng tốt hơn, ít cư dân sẽ phụ thuộc vào ô tô cá nhân hơn.",
            "note_vi": "Điều kiện loại 1 cực hữu ích khi viết hệ quả tích cực cho giải pháp ở Writing Task 2.",
        },
        "summary_vi": (
            "Một câu điều kiện dùng đúng giúp tăng ngay điểm đa dạng cấu trúc (Grammatical Range) trong cả Speaking và Writing. "
            "Chỉ cần phân biệt rõ: có thật ở hiện tại/tương lai → Loại 1; giả định không có thật ở hiện tại → Loại 2; "
            "giả định trái quá khứ → Loại 3."
        ),
        "main_structure": {
            "title": "3 loại Câu điều kiện & Unless (= If... not)",
            "pattern": "Loại 1 (Có thật):       If + S + V(hiện tại đơn),   S + will / can / may + V0\nLoại 2 (Giả hiện tại):  If + S + V2/ed (were),       S + would / could + V0\nLoại 3 (Trái quá khứ):  If + S + had + V3,           S + would have + V3\nUnless (= If ... not):  Unless + S + V(khẳng định),  S + will + V0",
            "note_vi": "KHÔNG bao giờ đặt 'will' hoặc 'would' ngay trong mệnh đề 'If' (sai: 'If it will rain...').",
        },
        "step_analysis": [
            {"step": "01", "title": "Trong vế 'If', lùi thì chứ không dùng 'will/would'", "desc": "Loại 1 dùng hiện tại đơn; Loại 2 dùng quá khứ đơn ('were' cho mọi ngôi ở văn viết); Loại 3 dùng 'had + V3'."},
            {"step": "02", "title": "Dùng Loại 1 & 2 nhiều nhất trong IELTS", "desc": "Task 2 giải pháp → Loại 1 ('If governments tax plastic, waste will decrease'). Speaking giả định → Loại 2 ('If I had more time, I would travel')."},
            {"step": "03", "title": "Cẩn thận dấu phủ định với 'Unless'", "desc": "'Unless' đã mang nghĩa 'Nếu KHÔNG', nên vế sau 'Unless' viết ở thể khẳng định."},
        ],
        "formulas": [
            {"label": "Loại 1 (Giải pháp Task 2)", "pattern": "If + Present Simple, S + will/can + V0", "example": "If schools teach coding early, students will adapt better to future jobs.", "vi": "Nếu trường dạy lập trình sớm, học sinh sẽ thích nghi tốt hơn với việc làm tương lai.", "note_vi": "Cực dễ áp dụng ở mọi đề Task 2."},
            {"label": "Loại 2 (Giả định)", "pattern": "If + Past Simple, S + would/could + V0", "example": "If I lived closer to my office, I would cycle to work every day.", "vi": "Nếu tôi sống gần văn phòng hơn, tôi sẽ đạp xe đi làm mỗi ngày.", "note_vi": "Rất tự nhiên cho Speaking Part 1 & Part 3."},
            {"label": "Loại 3 (Quá khứ)", "pattern": "If + had + V3, S + would have + V3", "example": "If I had studied vocabulary earlier, I would have passed the test easily.", "vi": "Nếu tôi học từ vựng sớm hơn, tôi đã đậu bài thi dễ dàng rồi.", "note_vi": "Nhớ đủ cả 2 vế: 'had + V3' và 'would have + V3'."},
            {"label": "Unless (= If not)", "pattern": "Unless + S + V(khẳng định), S + will + V0", "example": "Unless we cut emissions soon, climate change will worsen.", "vi": "Trừ khi chúng ta sớm cắt giảm khí thải, biến đổi khí hậu sẽ tệ hơn.", "note_vi": "Nhấn mạnh hậu quả nếu không hành động."},
        ],
        "common_mistakes": [
            {"wrong": "If the government will build more buses, traffic will improve.", "right": "If the government builds more buses, traffic will improve.", "why_vi": "Không dùng 'will' trong mệnh đề 'If'."},
            {"wrong": "If I have a million dollars, I would buy a house.", "right": "If I had a million dollars, I would buy a house.", "why_vi": "Vế chính dùng 'would' (Loại 2) → vế 'If' phải lùi về quá khứ đơn 'had'."},
            {"wrong": "If she studied harder last year, she would have passed.", "right": "If she had studied harder last year, she would have passed.", "why_vi": "Giả định trái quá khứ (Loại 3) → vế 'If' phải là 'had + V3'."},
        ],
        "checklist_vi": [
            "Mình chắc chắn không đặt 'will / would' ngay sau chữ 'If'?",
            "Mình phối hợp đúng cặp thì cho Loại 1 (V1 – will), Loại 2 (V2 – would) và Loại 3 (had V3 – would have V3)?",
            "Mình biết dùng 'Unless' để cảnh báo hệ quả trong Writing Task 2?",
        ],
        "quiz": [
            _q("easy", "Hoàn thành câu điều kiện loại 1: 'If it _____ tomorrow, we will cancel the trip.'", ["A. rains", "B. will rain", "C. rained"], "A. rains", "Mệnh đề 'If' loại 1 chia Hiện tại đơn ('rains')."),
            _q("easy", "Hoàn thành câu điều kiện loại 2: 'If I _____ more free time, I would learn Japanese.'", ["A. have", "B. had", "C. will have"], "B. had", "Vế sau có 'would' → vế 'If' lùi về Quá khứ đơn 'had'."),
            _q("easy", "Điền từ nối: '_____ you practise regularly, your speaking will not improve.'", ["A. If", "B. Unless", "C. Because"], "B. Unless", "'Unless' = Nếu không."),
            _q("medium", "Chọn câu điều kiện loại 2 ĐÚNG:", ["A. If public transport was free, more people will use it.", "B. If public transport were free, more people would use it.", "C. If public transport would be free, more people use it."], "B. If public transport were free, more people would use it.", "Loại 2 chuẩn: 'were ... would + V0'."),
            _q("medium", "Hoàn thành câu điều kiện loại 3: 'If they _____ earlier, they would not have missed the train.'", ["A. left", "B. had left", "C. have left"], "B. had left", "Vế sau 'would not have missed' → Loại 3 cần 'had + V3'."),
            _q("medium", "Câu nào đồng nghĩa với 'If we do not protect forests, many species will die out'?", ["A. Unless we protect forests, many species will die out.", "B. Unless we do not protect forests, many species will die out.", "C. Unless we protected forests, many species will die out."], "A. Unless we protect forests, many species will die out.", "'Unless' đã có nghĩa phủ định, không thêm 'do not'."),
            _q("hard", "Chọn câu điều kiện ĐÚNG cho giải pháp Task 2:", ["A. If strict fines are imposed, fewer drivers will break the speed limit.", "B. If strict fines will be imposed, fewer drivers break the speed limit.", "C. If strict fines were imposed, fewer drivers will break the speed limit."], "A. If strict fines are imposed, fewer drivers will break the speed limit.", "Loại 1 kết hợp Bị động hiện tại đơn ('are imposed') + 'will break'."),
            _q("hard", "Hoàn thành câu loại 3: 'I would have answered better if I _____ the question clearly.'", ["A. heard", "B. had heard", "C. would hear"], "B. had heard", "Loại 3 đảo vế 'If' ra sau vẫn giữ 'had + V3'."),
            _q("hard", "Phát hiện câu SAI:", ["A. If students get enough sleep, they can focus better.", "B. If I were you, I would take a short break.", "C. If he would study harder, he could get Band 6.0."], "C. If he would study harder, he could get Band 6.0.", "Không đặt 'would' trong vế 'If' — sửa thành 'If he studied harder'."),
        ],
        "production": [
            _p("fix", "Sửa lỗi câu điều kiện loại 1:", "If companies will allow flexible hours, employees will feel happier.", "If companies allow flexible hours, employees will feel happier.", ["if companies allow"], "Bỏ 'will' trong mệnh đề 'If'."),
            _p("rewrite", "Viết lại dùng 'Unless':", "If the city does not expand metro lines, traffic jams will get worse.", "Unless the city expands metro lines, traffic jams will get worse.", ["unless", "expands"], "Bỏ 'does not', chia 'expands' ở thể khẳng định."),
            _p("rewrite", "Chuyển sang Câu điều kiện loại 2 (giả định hiện tại):", "I don't have a car, so I can't drive to the countryside on weekends.", "If I had a car, I could drive to the countryside on weekends.", ["if i had", "could", "would"], "Lùi thì cả 2 vế: 'had' + 'could/would'."),
            _p("translate", "Dịch sang tiếng Anh (Loại 1 kết hợp giải pháp Task 2):", "Nếu trường học giảm áp lực thi cử, học sinh sẽ ít căng thẳng hơn.", "If schools reduce exam pressure, students will feel less stressed.", ["if schools reduce", "will"], "Vế If hiện tại đơn, vế chính dùng 'will'."),
        ],
    },
    {
        "id": "gr-14",
        "code": "14",
        "stage": "Chặng 3 · Ngữ pháp chuyên IELTS (5.0→5.5+)",
        "title": "Giới từ Thời gian, Nơi chốn & Số liệu (Task 1 & Listening)",
        "short_title": "Giới từ & Số liệu",
        "level": "Band 5.0–5.5",
        "goal_vi": "Dùng chính xác tuyệt đối 'in / on / at', 'from...to / between...and', và cặp dễ mất điểm nhất Task 1: 'increase BY' vs 'increase TO'!",
        "opening_example": {
            "en": "Between 2015 and 2024, online clothing sales rose by 26%, from 16% to 42%.",
            "vi": "Từ năm 2015 đến 2024, doanh số quần áo trực tuyến tăng thêm 26%, từ 16% lên tới 42%.",
            "note_vi": "Phân biệt sống còn: 'rose BY 26%' (tăng THÊM bao nhiêu) vs 'rose TO 42%' (tăng LÊN TỚI mốc nào).",
        },
        "summary_vi": (
            "Sai 1 giới từ nhỏ ở Writing Task 1 (viết 'increased to 20%' thay vì 'increased by 20%') là sai hoàn toàn bản chất "
            "số liệu! Tương tự, nắm chắc giới từ thời gian/nơi chốn giúp bạn nghe chuẩn Part 1 và viết tự nhiên hơn nhiều."
        ),
        "main_structure": {
            "title": "Bộ giới từ bắt buộc nhớ cho Task 1 & Đời sống",
            "pattern": "THỜI GIAN:  at + giờ (at 9 a.m.)  |  on + ngày/thứ (on Monday, on 14 March)  |  in + tháng/năm/mùa (in July, in 2024)\nKHOẢNG NĂM: from 2010 to 2020  |  between 2010 and 2020  (KHÔNG trộn 'between 2010 to 2020'!)\nSỐ LIỆU:    increase/drop BY + mức chênh lệch (by 15%)  |  increase/drop TO + mốc đích (to 60%)\n            a rise OF + mức chênh (an increase of 15%)  |  stand AT / peak AT + mốc điểm (peaked at 80%)",
            "note_vi": "Sau ĐỘNG TỪ dùng 'BY' (rose by 10%); sau DANH TỪ dùng 'OF' (a rise of 10%).",
        },
        "step_analysis": [
            {"step": "01", "title": "Kiểm tra cặp 'from...to' và 'between...and'", "desc": "Rất hay bị trộn sai thành 'between 2010 to 2020' — nhớ: between luôn đi với AND."},
            {"step": "02", "title": "Phân biệt BY (chênh lệch) vs TO (mốc mới) vs AT (đứng tại)", "desc": "Từ 20% lên 50%: increased BY 30%, TO 50%; started AT 20%."},
            {"step": "03", "title": "Dùng 'OF' sau danh từ chỉ xu hướng", "desc": "There was a sharp drop OF 20% (không dùng 'a drop by 20%')."},
        ],
        "formulas": [
            {"label": "Tăng thêm BY vs Lên tới TO", "pattern": "rose / fell + by [chênh] + from [A] to [B]", "example": "Electricity use increased by 15%, from 40% to 55%.", "vi": "Mức dùng điện tăng thêm 15%, từ 40% lên 55%.", "note_vi": "Câu mẫu Task 1 chính xác tuyệt đối."},
            {"label": "Danh từ xu hướng + OF", "pattern": "a sharp rise / drop + of + [chênh] + in + [đối tượng]", "example": "There was a slight decline of 4% in bus ridership.", "vi": "Có sự giảm nhẹ 4% ở lượng khách đi xe buýt.", "note_vi": "Cấu trúc 'There was a + Adj + N + of...' tăng điểm Grammar."},
            {"label": "Đứng tại / Đạt đỉnh AT", "pattern": "started at / stood at / peaked at + [số]", "example": "Visitor numbers peaked at 35,000 in July.", "vi": "Lượng khách đạt đỉnh ở mức 35.000 vào tháng Bảy.", "note_vi": "Luôn dùng 'at' với peak / stand / remain."},
            {"label": "Giới từ đi với động từ hay gặp", "pattern": "rely on / lead to / invest in / focus on / suffer from", "example": "Many young workers rely heavily on coffee to stay awake.", "vi": "Nhiều nhân viên trẻ phụ thuộc nhiều vào cà phê để tỉnh táo.", "note_vi": "Thuộc đúng giới từ đi kèm động từ giúp hết lỗi vụn vặt."},
        ],
        "common_mistakes": [
            {"wrong": "Between 2000 to 2025, car ownership fell.", "right": "Between 2000 and 2025, car ownership fell.", "why_vi": "'between' bắt buộc đi với 'and', còn 'from' đi với 'to'."},
            {"wrong": "There was an increase by 10% in online shopping.", "right": "There was an increase of 10% in online shopping.", "why_vi": "Sau danh từ 'an increase' dùng giới từ 'of'."},
            {"wrong": "The class starts in Monday at July.", "right": "The class starts on Monday in July.", "why_vi": "Thứ/ngày dùng 'on', tháng/năm dùng 'in', giờ dùng 'at'."},
        ],
        "checklist_vi": [
            "Mình phân biệt chắc 'rose by 10%' (chênh lệch) vs 'rose to 50%' (mốc đạt tới)?",
            "Mình không bao giờ viết nhầm 'between 2010 to 2020'?",
            "Mình nhớ 'a rise OF + số' (danh từ) khác với 'rose BY + số' (động từ)?",
        ],
        "quiz": [
            _q("easy", "Chọn giới từ đúng: 'The workshop begins _____ 9:30 a.m. _____ Friday.'", ["A. in / on", "B. at / on", "C. on / at"], "B. at / on", "Giờ dùng 'at', thứ/ngày dùng 'on'."),
            _q("easy", "Chọn cặp đúng: '_____ 2010 _____ 2024, recycling rates doubled.'", ["A. Between / to", "B. Between / and", "C. From / and"], "B. Between / and", "'Between A and B' hoặc 'From A to B'."),
            _q("easy", "Điền giới từ: 'Many cities suffer _____ severe traffic congestion.'", ["A. from", "B. of", "C. with"], "A. from", "Cụm cố định: 'suffer from'."),
            _q("medium", "Số liệu tăng từ 20% lên 35%. Câu nào diễn tả ĐÚNG?", ["A. The rate increased to 15%.", "B. The rate increased by 15%.", "C. The rate increased at 15%."], "B. The rate increased by 15%.", "Chênh lệch 35 - 20 = 15% → dùng 'increased BY 15%'."),
            _q("medium", "Điền giới từ sau danh từ: 'The chart shows a steady rise _____ 12% in metro use.'", ["A. by", "B. of", "C. at"], "B. of", "Sau danh từ 'a rise / an increase' dùng 'of'."),
            _q("medium", "Điền giới từ: 'Museum attendance peaked _____ 35,000 visitors in July.'", ["A. to", "B. by", "C. at"], "C. at", "'peak at + số liệu' = đạt đỉnh tại mức nào."),
            _q("hard", "Chọn câu Task 1 ĐÚNG giới từ hoàn toàn:", ["A. From 2000 to 2025, car use dropped by 23%, from 54% to 31%.", "B. Between 2000 to 2025, car use dropped to 23%, from 54% to 31%.", "C. From 2000 and 2025, car use dropped of 23%, to 31%."], "A. From 2000 to 2025, car use dropped by 23%, from 54% to 31%.", "Chính xác cả 3 cặp: from...to, dropped by (chênh), from A to B."),
            _q("hard", "Điền cặp giới từ: 'Governments should invest _____ renewable energy instead of relying _____ coal.'", ["A. on / in", "B. in / on", "C. to / on"], "B. in / on", "'invest in' + 'rely on'."),
            _q("hard", "Sửa lỗi giới từ: 'There was a dramatic fall by 40% in landfill waste.'", ["A. Đổi 'by' → 'of'", "B. Đổi 'in' → 'at'", "C. Đổi 'dramatic' → 'dramatically'"], "A. Đổi 'by' → 'of'", "Sau danh từ 'a fall' dùng 'of'."),
        ],
        "production": [
            _p("fix", "Sửa 2 lỗi giới từ trong câu Task 1:", "Between 2015 to 2025, online grocery sales rose of 15%, to 19%.", "Between 2015 and 2025, online grocery sales rose by 15%, to 19%.", ["and 2025", "rose by 15%"], "'Between...and' và động từ 'rose by'."),
            _p("rewrite", "Viết lại dùng cấu trúc danh từ 'There was a sharp rise of...':", "Bicycle commuting increased sharply by 10% from 2000 to 2025.", "There was a sharp rise of 10% in bicycle commuting from 2000 to 2025.", ["rise of 10%", "increase of 10%"], "Sau danh từ 'rise/increase' dùng 'of'."),
            _p("translate", "Dịch sang tiếng Anh (dùng 'peaked at'):", "Lượng khách du lịch đạt đỉnh ở mức 35 nghìn người vào tháng Bảy.", "The number of tourists peaked at 35 thousand in July.", ["peaked at", "in july"], "Tháng dùng 'in', đạt đỉnh dùng 'peaked at'."),
            _p("fix", "Sửa lỗi giới từ đi với động từ:", "Young people depend too much in smartphones, which leads on less face-to-face communication.", "Young people depend too much on smartphones, which leads to less face-to-face communication.", ["depend", "on", "leads to"], "'depend on' và 'lead to'."),
        ],
    },
    {
        "id": "gr-15",
        "code": "15",
        "stage": "Chặng 3 · Ngữ pháp chuyên IELTS (5.0→5.5+)",
        "title": "Từ nối mạch lạc & Tránh lặp từ (Cohesion & Referencing)",
        "short_title": "Từ nối & Tránh lặp từ",
        "level": "Band 5.0–5.5",
        "goal_vi": "Ghi điểm tiêu chí Coherence & Cohesion (25%) bằng cách dùng đúng nhóm từ nối và đại từ tham chiếu ('this, these, such + N, the former').",
        "opening_example": {
            "en": "Private vehicles release large amounts of exhaust fumes. This problem severely affects urban air quality.",
            "vi": "Phương tiện cá nhân thải ra lượng lớn khí thải. Vấn đề này ảnh hưởng nghiêm trọng đến chất lượng không khí đô thị.",
            "note_vi": "Dùng 'This problem' (This + Danh từ tóm ý) để nối 2 câu cực tự nhiên thay vì lặp từ hoặc nhồi từ nối giả tạo.",
        },
        "summary_vi": (
            "Tiêu chí Coherence & Cohesion chiếm 25% điểm Writing. Học viên Band 5.0 thường mắc 2 lỗi: "
            "(1) lặp đi lặp lại một danh từ trong mọi câu, và (2) lạm dụng 'Firstly, Secondly, Moreover, In addition' "
            "một cách máy móc. Dùng kết hợp từ nối đúng chức năng + kỹ thuật tham chiếu ('This + Noun') sẽ khắc phục triệt để."
        ),
        "main_structure": {
            "title": "4 nhóm Từ nối & Kỹ thuật Tham chiếu (This + N)",
            "pattern": "Bổ sung ý:    Furthermore, / Moreover, / In addition,  + S + V\nTương phản:   However, / On the other hand, / In contrast,  + S + V\nKết quả:      Therefore, / As a result, / Consequently,  + S + V\nVí dụ:        For example, / For instance,  + S + V  |  such as + Noun / V-ing\nTham chiếu:   This issue / These measures / Such policies (thay cho ý cả câu trước)",
            "note_vi": "CHÚ Ý: 'For example,' theo sau là cả câu (S + V); còn 'such as' theo sau là danh từ liệt kê (KHÔNG có S + V)!",
        },
        "step_analysis": [
            {"step": "01", "title": "Phân biệt 'For example,' và 'such as'", "desc": "Sau 'For example,' viết 1 câu hoàn chỉnh có S+V. Sau 'such as' chỉ liệt kê cụm danh từ (such as buses and trains)."},
            {"step": "02", "title": "Dùng 'This / These + Danh từ bao quát'", "desc": "Câu trước nói về tắc đường & khói bụi → câu sau mở bằng 'These urban issues...' hoặc 'This trend...'."},
            {"step": "03", "title": "Đặt đúng dấu phẩy sau trạng từ nối đầu câu", "desc": "Luôn có dấu phẩy sau: However, / Therefore, / As a result, / For instance, / In conclusion,."},
        ],
        "formulas": [
            {"label": "Kết quả (As a result,)", "pattern": "Clause 1. As a result, / Therefore, + Clause 2", "example": "Many offices allow remote work. As a result, commuters save hours each week.", "vi": "Nhiều văn phòng cho làm từ xa. Kết quả là người đi làm tiết kiệm hàng giờ mỗi tuần.", "note_vi": "Rất rõ quan hệ nhân–quả trong đoạn PEEL."},
            {"label": "Liệt kê (such as)", "pattern": "N + such as + N1, N2, and N3", "example": "Outdoor activities such as cycling and swimming improve heart health.", "vi": "Các hoạt động ngoài trời như đạp xe và bơi lội giúp cải thiện tim mạch.", "note_vi": "Không đặt 'such as' ở đầu câu độc lập."},
            {"label": "Tóm ý (This + Noun)", "pattern": "This trend / problem / approach + V", "example": "More people are buying electric vehicles. This shift helps cut carbon emissions.", "vi": "Ngày càng nhiều người mua xe điện. Sự chuyển dịch này giúp giảm khí thải carbon.", "note_vi": "Đẩy điểm Coherence & Cohesion lên 6.0 rất dễ."},
            {"label": "Tương phản 2 phía", "pattern": "On the one hand, ... On the other hand, ...", "example": "On the one hand, online study is cheap. On the other hand, it lacks direct interaction.", "vi": "Một mặt, học online rẻ. Mặt khác, nó thiếu tương tác trực tiếp.", "note_vi": "Dùng trọn cặp cho bài Discussion / Adv-Disadv."},
        ],
        "common_mistakes": [
            {"wrong": "Many sports are good for health. Such as swimming and running.", "right": "Many sports, such as swimming and running, are good for health.", "why_vi": "Không tách 'Such as...' thành một câu riêng (thiếu động từ chính)."},
            {"wrong": "For example, buses, trains, and bicycles.", "right": "For example, citizens can travel by bus, train, or bicycle.", "why_vi": "Sau 'For example,' nên viết một mệnh đề hoàn chỉnh S + V."},
            {"wrong": "Therefore traffic is terrible, I leave early.", "right": "Traffic is terrible. Therefore, I leave early.", "why_vi": "'Therefore' đứng đầu câu kết quả (hoặc sau dấu chấm phẩy), không thay thế 'Because'."},
        ],
        "checklist_vi": [
            "Mình phân biệt chắc cách dùng 'For example, + S + V' vs 'such as + Noun'?",
            "Mình có dùng kỹ thuật 'This problem / This trend / These measures' để nối câu thay vì lặp từ?",
            "Mình nhớ đặt dấu phẩy ngay sau 'However, / Therefore, / As a result, / In addition,'?",
        ],
        "quiz": [
            _q("easy", "Chọn từ nối chỉ kết quả: 'She studied consistently. _____, she reached Band 6.0.'", ["A. However", "B. As a result", "C. Although"], "B. As a result", "Chỉ kết quả ở câu sau → 'As a result,'."),
            _q("easy", "Chọn cụm liệt kê đúng: 'Renewable sources _____ solar and wind power are becoming cheaper.'", ["A. for example", "B. such as", "C. therefore"], "B. such as", "Liệt kê cụm danh từ giữa câu → 'such as'."),
            _q("easy", "Chọn từ nối tương phản đúng dấu câu:", ["A. However he tried, he failed.", "B. He tried hard. However, he still missed the deadline.", "C. He tried hard, however he missed the deadline."], "B. He tried hard. However, he still missed the deadline.", "'However,' đứng sau dấu chấm + có dấu phẩy."),
            _q("medium", "Chọn câu dùng 'such as' ĐÚNG ngữ pháp:", ["A. Many hobbies relieve stress. Such as painting and gardening.", "B. Many hobbies, such as painting and gardening, relieve stress.", "C. Such as painting and gardening relieve stress."], "B. Many hobbies, such as painting and gardening, relieve stress.", "Không tách 'Such as...' thành câu cụt."),
            _q("medium", "Chọn cụm tham chiếu HAY NHẤT: 'Cities are building wider pavements and safer crossings. _____ encourage more people to walk.'", ["A. It", "B. These measures", "C. This measure"], "B. These measures", "2 biện pháp số nhiều → 'These measures' + động từ số nhiều 'encourage'."),
            _q("medium", "Chọn câu ĐÚNG với 'Therefore':", ["A. Therefore it rained, we stayed inside.", "B. It rained heavily. Therefore, we stayed inside.", "C. It rained heavily, therefore we stayed inside."], "B. It rained heavily. Therefore, we stayed inside.", "'Therefore,' mở câu kết quả sau dấu chấm hoặc chấm phẩy."),
            _q("hard", "Trong đoạn văn nói về tác hại của thức khuya, câu nào nối ý MẠCH LẠC NHẤT?", ["A. This unhealthy habit often results in poor concentration at school.", "B. Thing often results in poor concentration at school.", "C. Because of this, so students have poor concentration."], "A. This unhealthy habit often results in poor concentration at school.", "'This unhealthy habit' tóm gọn và tránh lặp từ rất chuyên nghiệp."),
            _q("hard", "Chọn cặp nối đúng cho bài Advantages & Disadvantages:", ["A. On the one hand ... On the other hand ...", "B. On one hand ... In another hand ...", "C. In the one hand ... On the other hand ..."], "A. On the one hand ... On the other hand ...", "Cụm chuẩn: 'On the one hand ... On the other hand ...'."),
            _q("hard", "Điền từ nối phù hợp: 'Private cars offer comfort. _____, they contribute heavily to air pollution.'", ["A. Furthermore", "B. In contrast", "C. Consequently"], "B. In contrast", "2 vế đối lập (ưu điểm vs nhược điểm) → 'In contrast,' / 'However,'."),
        ],
        "production": [
            _p("fix", "Sửa lỗi câu cụt với 'Such as':", "Students can learn useful soft skills at university. Such as teamwork and time management.", "Students can learn useful soft skills at university, such as teamwork and time management.", ["such as teamwork"], "Gộp vào chung 1 câu sau dấu phẩy."),
            _p("combine", "Nối 2 câu dùng '. As a result,' hoặc '. Therefore,':", "Fast food is quick and inexpensive. Many busy workers eat it several times a week.", "Fast food is quick and inexpensive. As a result, many busy workers eat it several times a week.", ["as a result,", "therefore,"], "Đặt dấu chấm trước và dấu phẩy sau từ nối kết quả."),
            _p("rewrite", "Viết lại câu 2 dùng kỹ thuật tham chiếu 'This trend' để tránh lặp từ:", "More young people are moving to major cities. Moving to major cities puts pressure on housing.", "More young people are moving to major cities. This trend puts pressure on housing.", ["this trend"], "Thay cụm lặp 'Moving to major cities' bằng 'This trend'."),
            _p("translate", "Dịch sang tiếng Anh (dùng 'such as'):", "Các thiết bị hiện đại như điện thoại thông minh và máy tính bảng giúp việc học tiện lợi hơn.", "Modern devices such as smartphones and tablets make learning more convenient.", ["such as", "make"], "Dùng 'such as' giữa câu, không tách câu riêng."),
        ],
    },
    {
        "id": "gr-16",
        "code": "16",
        "stage": "Chặng 3 · Ngữ pháp chuyên IELTS (5.0→5.5+)",
        "title": "Khung mẫu câu ăn điểm chắc cho Speaking & Writing 5.0–5.5",
        "short_title": "Khung câu ăn điểm 5.5",
        "level": "Band 5.0–5.5+",
        "goal_vi": "Tổng hợp 6 bộ khung câu thực dụng giúp bạn ghép ý nhanh khi thi Speaking và viết trọn vẹn Mở–Thân–Kết Writing không bị bí chữ.",
        "opening_example": {
            "en": "From my perspective, learning a foreign language is beneficial because it opens up better career prospects.",
            "vi": "Theo góc nhìn của tôi, học ngoại ngữ rất có lợi vì nó mở ra triển vọng nghề nghiệp tốt hơn.",
            "note_vi": "Khung câu 3 mảnh: Nêu quan điểm + Khẳng định + Giải thích 'because' — an toàn, rõ ràng, chắc điểm 5.5+.",
        },
        "summary_vi": (
            "Khi vào phòng thi, bạn không kịp nghĩ cấu trúc phức tạp từ con số 0. Sở hữu sẵn 6 khung câu chắc chắn "
            "cho việc nêu quan điểm, giải thích nguyên nhân, đưa ví dụ, nêu nhượng bộ và đưa giải pháp sẽ giúp bạn "
            "nói trôi chảy và viết đủ 250 từ đúng giờ."
        ),
        "main_structure": {
            "title": "6 khung câu đa năng dùng được cho hầu hết mọi đề IELTS",
            "pattern": "1. Quan điểm:  In my opinion / Personally, I believe that + S + V\n2. Lý do:      The main reason for this is that + S + V\n3. Ví dụ:      For instance, + S + V  |  Take [X] as a clear example.\n4. Giải pháp:  One effective solution would be to + V0\n5. Nhượng bộ:  While it is true that + [vế phụ], I still believe that + [ý chính]\n6. Kết luận:   In conclusion, although [A], [B] remains more important.",
            "note_vi": "Học thuộc khung, thay từ khóa theo chủ đề — đảm bảo vừa đúng ngữ pháp vừa đủ đa dạng câu phức!",
        },
        "step_analysis": [
            {"step": "01", "title": "Speaking Part 1: Trả lời theo 3 bước (A.R.E)", "desc": "Answer (trả lời thẳng) → Reason (vì sao) → Example (ví dụ nhỏ từ bản thân)."},
            {"step": "02", "title": "Writing Task 2: Mở bài chỉ cần 2 câu", "desc": "Câu 1: Paraphrase đề bài. Câu 2: Nêu rõ lập trường của bạn ('In my opinion, I completely agree...')."},
            {"step": "03", "title": "Dành 3 phút cuối rà soát 4 lỗi cốt tử", "desc": "Kiểm tra: Comma Splice, chia động từ Chủ–Vị, mạo từ/số nhiều và thì động từ."},
        ],
        "formulas": [
            {"label": "Speaking Part 1 (A.R.E)", "pattern": "Yes, definitely. Mainly because... For example,...", "example": "Yes, I enjoy cooking at home, mainly because it is healthier. For instance, I usually prepare quick meals after work.", "vi": "Có chứ, tôi thích nấu ăn ở nhà, chủ yếu vì nó lành mạnh hơn. Ví dụ, tôi thường nấu bữa nhanh sau giờ làm.", "note_vi": "Kéo dài câu trả lời tự nhiên lên 2–3 câu."},
            {"label": "Speaking Part 2 (Mở đầu)", "pattern": "I would like to talk about [X], which...", "example": "I would like to talk about a quiet café near my university, which I often visit on weekends.", "vi": "Tôi muốn kể về một quán cà phê yên tĩnh gần trường đại học mà tôi hay ghé cuối tuần.", "note_vi": "Ghi ngay 1 câu phức có ', which' ngay giây đầu tiên!"},
            {"label": "Writing Task 2 (Giải pháp)", "pattern": "One practical solution is for [A] to [V0]", "example": "One practical solution is for schools to include daily physical exercise.", "vi": "Một giải pháp thực tế là nhà trường đưa thể dục hàng ngày vào lịch học.", "note_vi": "Rất gọn và đúng chuẩn học thuật."},
            {"label": "Writing Task 2 (Kết bài)", "pattern": "In conclusion, although [A], I believe [B].", "example": "In conclusion, although online study has some drawbacks, I believe its benefits are far greater.", "vi": "Tóm lại, dù học online có vài hạn chế, tôi tin lợi ích của nó lớn hơn nhiều.", "note_vi": "Chốt bài gọn 1 câu phức cân đối."},
        ],
        "common_mistakes": [
            {"wrong": "In my opinion, I think that... (lặp nghĩa)", "right": "In my opinion, ... HOẶC Personally, I believe that...", "why_vi": "Không ghép chung 'In my opinion' với 'I think'."},
            {"wrong": "In a nutshell / All in all, to sum up...", "right": "In conclusion, ...", "why_vi": "Tránh cụm quá suồng sã ('In a nutshell') hoặc dùng 2 cụm kết bài cùng lúc."},
            {"wrong": "According to me, smartphones are useful.", "right": "In my view / From my perspective, smartphones are useful.", "why_vi": "Tiếng Anh KHÔNG dùng 'According to me' — dùng 'According to experts/a survey' cho người khác."},
        ],
        "checklist_vi": [
            "Mình đã bỏ hẳn cụm sai 'According to me' và cụm lặp 'In my opinion, I think'?",
            "Mình thuộc ít nhất 1 khung Mở bài, 1 khung Giải pháp và 1 khung Kết bài Task 2?",
            "Mình tập áp dụng công thức A.R.E (Trả lời + Lý do + Ví dụ) cho Speaking Part 1?",
        ],
        "quiz": [
            _q("easy", "Cụm nêu quan điểm nào ĐÚNG tiếng Anh tự nhiên?", ["A. According to me,", "B. In my opinion, I think that", "C. From my perspective,"], "C. From my perspective,", "Không dùng 'According to me' hay lặp 'In my opinion, I think'."),
            _q("easy", "Câu mở đầu nào TỐT NHẤT cho Speaking Part 2 Cue Card?", ["A. Today I talk a book.", "B. I would like to talk about a book that changed my mindset.", "C. My topic is book."], "B. I would like to talk about a book that changed my mindset.", "Có ngay câu phức mệnh đề quan hệ tự nhiên."),
            _q("easy", "Chọn khung câu giải pháp ĐÚNG ngữ pháp:", ["A. One effective solution is to improve public buses.", "B. One effective solution is improve public buses.", "C. One effective solution to improve public buses."], "A. One effective solution is to improve public buses.", "Cấu trúc 'is to + V0'."),
            _q("medium", "Chọn câu Kết bài Writing Task 2 chuẩn học thuật:", ["A. In conclusion, although remote work has challenges, its advantages outweigh the drawbacks.", "B. In a nutshell, remote work good and bad.", "C. Finally, although remote work has challenges, but it is good."], "A. In conclusion, although remote work has challenges, its advantages outweigh the drawbacks.", "Câu phức chuẩn, không lặp 'although... but'."),
            _q("medium", "Hoàn thành khung nhượng bộ: '_____ it is true that cars are convenient, they cause severe pollution.'", ["A. Despite", "B. While", "C. Because of"], "B. While", "'While it is true that + S + V, ...' là khung nhượng bộ cực đẹp."),
            _q("medium", "Trong Speaking Part 1: 'Do you like reading?' Câu trả lời nào đúng công thức A.R.E?", ["A. Yes, I do.", "B. Yes, I really enjoy reading, mainly because it helps me unwind. For example, I read a few pages before bed every night.", "C. Reading is important in modern society for economic growth."], "B. Yes, I really enjoy reading, mainly because it helps me unwind. For example, I read a few pages before bed every night.", "Đủ Answer + Reason + Example và tự nhiên như văn nói."),
            _q("hard", "Hoàn thành khung giải pháp: 'One practical approach is _____ governments _____ subsidise train fares.'", ["A. for / to", "B. to / for", "C. of / to"], "A. for / to", "Cấu trúc: 'is for + [ai đó] + to + V0'."),
            _q("hard", "Chọn câu mở bài Task 2 paraphrase TỐT nhất cho đề 'Should children learn a foreign language at primary school?':", ["A. Today I will write about should children learn a foreign language at primary school.", "B. Whether young children should start learning a second language in primary school is widely debated.", "C. Foreign language is very good for primary school children."], "B. Whether young children should start learning a second language in primary school is widely debated.", "Paraphrase sạch đẹp dùng mệnh đề danh ngữ 'Whether...'."),
            _q("hard", "Câu nào mắc lỗi diễn đạt cần tránh trong Writing Task 2?", ["A. It is widely acknowledged that exercise improves mood.", "B. According to me, schools should ban junk food.", "C. Take Japan as a clear example of efficient rail transport."], "B. According to me, schools should ban junk food.", "Tuyệt đối tránh 'According to me'."),
        ],
        "production": [
            _p("fix", "Sửa lỗi diễn đạt lặp & sai cụm:", "According to me, I think that learning English is very important for our future.", "From my perspective, learning English is very important for our future.", ["perspective", "opinion", "believe"], "Bỏ 'According to me, I think' — dùng 1 cụm chuẩn duy nhất."),
            _p("rewrite", "Viết 1 câu giải pháp dùng khung 'One practical solution is for ... to ...':", "Universities should provide more career workshops for students.", "One practical solution is for universities to provide more career workshops for students.", ["solution is for", "to provide"], "Ghép chủ thể vào sau 'for' và động từ sau 'to'."),
            _p("rewrite", "Viết 1 câu kết bài Task 2 dùng 'In conclusion, although...':", "Online learning has some distractions. Its flexibility is a bigger advantage.", "In conclusion, although online learning has some distractions, its flexibility is a bigger advantage.", ["in conclusion", "although"], "Nhớ không dùng chữ 'but' ở vế sau."),
            _p("translate", "Dịch sang tiếng Anh (áp dụng khung Speaking Part 1 A.R.E):", "Tôi rất thích đi du lịch, chủ yếu vì nó giúp tôi thư giãn và học hỏi văn hóa mới.", "I really enjoy travelling, mainly because it helps me relax and learn about new cultures.", ["enjoy travelling", "mainly because"], "Kết hợp 'enjoy + V-ing' và 'mainly because'."),
        ],
    },
]
