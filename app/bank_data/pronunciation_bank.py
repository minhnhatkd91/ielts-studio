"""6 Pronunciation & IPA foundation lessons + 20 IELTS Listening Part 1 Number/Spelling/Distractor drills."""

from __future__ import annotations

from typing import Any


PRONUNCIATION_LESSONS: list[dict[str, Any]] = [
    {
        "id": "pr-01",
        "code": "01",
        "title": "Nguyên âm dài – ngắn & Cặp dễ nhầm",
        "subtitle": "Minimal Pairs: /iː/ vs /ɪ/, /uː/ vs /ʊ/, /æ/ vs /e/, /ɔː/ vs /ɒ/",
        "band_impact": "Tránh hiểu nhầm từ trong Listening & nói rõ nguyên âm trong Speaking 5.0–5.5",
        "goal_vi": "Phân biệt và phát âm rõ 4 cặp nguyên âm mà người Việt hay đọc giống hệt nhau (như sheep/ship, live/leave, bad/bed).",
        "rules": [
            {"title": "/iː/ (dài, cười nhẹ) vs /ɪ/ (ngắn, thả lỏng)", "detail": "/iː/ kéo căng khóe miệng như đang cười (sheep, seat, leave). /ɪ/ thả lỏng môi, âm ngắn và hơi gần 'ê' nhẹ (ship, sit, live)."},
            {"title": "/uː/ (chu môi dài) vs /ʊ/ (ngắn, thả lỏng)", "detail": "/uː/ chu môi tròn và giữ hơi dài (food, pool, fool). /ʊ/ mở nhẹ môi, bật nhanh (foot, pull, full)."},
            {"title": "/æ/ (mở miệng rộng) vs /e/ (vừa phải)", "detail": "/æ/ hạ hàm sâu, miệng mở rộng như sắp nói 'a' nhưng phát ra gần 'e' (bad, man, pan). /e/ đọc gọn giống 'e' tiếng Việt (bed, men, pen)."},
            {"title": "/ɔː/ (tròn môi dài) vs /ɒ/ (mở ngắn)", "detail": "/ɔː/ tròn môi kéo dài (short, port, walk). /ɒ/ mở hàm ngắn gọn (shot, pot, want)."},
        ],
        "pairs": [
            {"a": "sheep", "ipa_a": "/ʃiːp/", "meaning_a": "con cừu", "b": "ship", "ipa_b": "/ʃɪp/", "meaning_b": "con tàu", "sentence": "The sheep were loaded onto the ship."},
            {"a": "leave", "ipa_a": "/liːv/", "meaning_a": "rời đi", "b": "live", "ipa_b": "/lɪv/", "meaning_b": "sinh sống", "sentence": "I live near the station and leave at seven."},
            {"a": "fool", "ipa_a": "/fuːl/", "meaning_a": "kẻ ngốc", "b": "full", "ipa_b": "/fʊl/", "meaning_b": "đầy, no", "sentence": "The bus is completely full this morning."},
            {"a": "bad", "ipa_a": "/bæd/", "meaning_a": "tệ, xấu", "b": "bed", "ipa_b": "/bed/", "meaning_b": "cái giường", "sentence": "A bad mattress makes a hard bed."},
            {"a": "man", "ipa_a": "/mæn/", "meaning_a": "1 người đàn ông", "b": "men", "ipa_b": "/men/", "meaning_b": "nhiều người đàn ông", "sentence": "One man stayed, while three men left."},
            {"a": "walk", "ipa_a": "/wɔːk/", "meaning_a": "đi bộ", "b": "work", "ipa_b": "/wɜːk/", "meaning_b": "làm việc", "sentence": "I walk to work every weekday."},
        ],
        "quiz": [
            {"prompt": "Nghe câu mẫu và chọn từ đúng xuất hiện trong câu:", "speak_text": "Please take a seat near the window.", "options": ["seat (/siːt/ - chỗ ngồi)", "sit (/sɪt/ - ngồi)", "sheet (/ʃiːt/ - tờ giấy)"], "answer": "seat (/siːt/ - chỗ ngồi)", "explanation_vi": "'take a seat' dùng nguyên âm dài /iː/."},
            {"prompt": "Cặp từ nào khác nhau ở nguyên âm /æ/ và /e/?", "speak_text": "bad, bed", "options": ["bad / bed", "pool / pull", "sheep / ship"], "answer": "bad / bed", "explanation_vi": "bad /bæd/ (mở hàm rộng) khác bed /bed/ (e ngắn)."},
            {"prompt": "Nghe và xác định từ đúng nghĩa 'rời khỏi':", "speak_text": "The train will leave at nine thirty.", "options": ["leave (/liːv/)", "live (/lɪv/)", "life (/laɪf/)"], "answer": "leave (/liːv/)", "explanation_vi": "leave /liːv/ kéo dài hơn live /lɪv/."},
            {"prompt": "Từ nào chứa nguyên âm ngắn /ʊ/ (KHÔNG phải /uː/)?", "speak_text": "book, food, pool", "options": ["book (/bʊk/)", "food (/fuːd/)", "pool (/puːl/)"], "answer": "book (/bʊk/)", "explanation_vi": "book, good, foot, full dùng âm ngắn /ʊ/."},
            {"prompt": "Nghe câu mẫu và chọn đúng động từ:", "speak_text": "Many commuters walk to the metro station.", "options": ["walk (/wɔːk/)", "work (/wɜːk/)", "wake (/weɪk/)"], "answer": "walk (/wɔːk/)", "explanation_vi": "walk /wɔːk/ âm tròn môi, KHÔNG đọc giống work /wɜːk/."},
            {"prompt": "Dạng số nhiều 'nhiều người đàn ông' phát âm thế nào?", "speak_text": "men", "options": ["men /men/", "man /mæn/", "main /meɪn/"], "answer": "men /men/", "explanation_vi": "man /mæn/ (số ít) → men /men/ (số nhiều)."},
        ],
    },
    {
        "id": "pr-02",
        "code": "02",
        "title": "Phụ âm khó người Việt hay đọc lẫn",
        "subtitle": "Consonants: /θ/ vs /ð/, /ʃ/ vs /s/, /tʃ/ vs /dʒ/, /r/ vs /l/",
        "band_impact": "Khắc phục lỗi đọc 'think' thành 'tinh/sinh' và 'she' thành 'see' trong Speaking",
        "goal_vi": "Đặt đúng vị trí lưỡi cho các phụ âm không có trong tiếng Việt (/θ/, /ð/, /ʃ/, /tʃ/, /dʒ/) và tách rõ cụm phụ âm đầu.",
        "rules": [
            {"title": "/θ/ (vô thanh) & /ð/ (hữu thanh) — 'Thè nhẹ đầu lưỡi'", "detail": "Đặt đầu lưỡi kẹp nhẹ giữa hai hàm răng và thổi hơi: không rung cổ là /θ/ (think, three, month); rung cổ họng là /ð/ (this, that, weather). Không đọc thành /t/ hay /d/."},
            {"title": "/ʃ/ (chu môi) vs /s/ (cười nhẹ)", "detail": "/ʃ/ chu môi tròn như ra hiệu 'suỵt' (she, shop, nation). /s/ kéo nhẹ khóe miệng, xì hơi qua kẽ răng (see, stop, city)."},
            {"title": "/tʃ/ (bật hơi) vs /dʒ/ (rung cổ)", "detail": "/tʃ/ bật mạnh hơi vô thanh (cheap, chair, watch). /dʒ/ giữ cùng khẩu hình nhưng rung cổ họng (jeep, job, large)."},
            {"title": "/r/ (cong lưỡi không chạm vòm) vs /l/ (đầu lưỡi chạm chân răng trên)", "detail": "Khi đọc /r/ (right, rice), cuộn nhẹ đầu lưỡi về sau và hơi chu môi. Khi đọc /l/ (light, lice), đặt đầu lưỡi chạm ngay sau răng cửa trên."},
        ],
        "pairs": [
            {"a": "think", "ipa_a": "/θɪŋk/", "meaning_a": "suy nghĩ", "b": "sink", "ipa_b": "/sɪŋk/", "meaning_b": "chìm / bồn rửa", "sentence": "I think the kitchen sink is leaking."},
            {"a": "three", "ipa_a": "/θriː/", "meaning_a": "số 3", "b": "tree", "ipa_b": "/triː/", "meaning_b": "cái cây", "sentence": "There are three tall trees outside."},
            {"a": "she", "ipa_a": "/ʃiː/", "meaning_a": "cô ấy", "b": "see", "ipa_b": "/siː/", "meaning_b": "nhìn thấy", "sentence": "She can see the sea from her balcony."},
            {"a": "cheap", "ipa_a": "/tʃiːp/", "meaning_a": "rẻ", "b": "jeep", "ipa_b": "/dʒiːp/", "meaning_b": "xe jeep", "sentence": "A cheap used jeep is hard to find."},
            {"a": "right", "ipa_a": "/raɪt/", "meaning_a": "đúng / bên phải", "b": "light", "ipa_b": "/laɪt/", "meaning_b": "ánh sáng / nhẹ", "sentence": "Turn right at the second traffic light."},
            {"a": "weather", "ipa_a": "/ˈweð.ər/", "meaning_a": "thời tiết", "b": "letter", "ipa_b": "/ˈlet.ər/", "meaning_b": "bức thư", "sentence": "The weather today is much warmer."},
        ],
        "quiz": [
            {"prompt": "Từ nào bắt đầu bằng âm /θ/ (thè nhẹ lưỡi, KHÔNG rung cổ)?", "speak_text": "thank, this, they", "options": ["thank (/θæŋk/)", "this (/ðɪs/)", "they (/ðeɪ/)"], "answer": "thank (/θæŋk/)", "explanation_vi": "thank, think, three dùng /θ/ vô thanh; this, they dùng /ð/ hữu thanh."},
            {"prompt": "Nghe câu mẫu và chọn từ đúng:", "speak_text": "Turn right after the green traffic light.", "options": ["Turn right ... traffic light", "Turn light ... traffic right", "Turn night ... traffic light"], "answer": "Turn right ... traffic light", "explanation_vi": "right /raɪt/ cong lưỡi; light /laɪt/ đầu lưỡi chạm chân răng."},
            {"prompt": "Âm đầu của 'education' ở âm tiết thứ 3 (-ca-) hay âm /ʃ/ nằm ở đâu?", "speak_text": "information", "options": ["Đuôi -tion đọc là /ʃən/", "Đuôi -tion đọc là /sən/", "Đuôi -tion đọc là /tən/"], "answer": "Đuôi -tion đọc là /ʃən/", "explanation_vi": "Mọi từ đuôi -tion (nation, education, solution) đều chứa âm chu môi /ʃ/."},
            {"prompt": "Nghe và phân biệt giữa 'cheap' và 'sheep':", "speak_text": "Public transport is much cheaper than driving.", "options": ["cheaper (/tʃiː.pər/)", "sheeper", "keeper"], "answer": "cheaper (/tʃiː.pər/)", "explanation_vi": "cheap bắt đầu bằng âm bật /tʃ/."},
            {"prompt": "Từ nào chứa âm rung cổ /dʒ/?", "speak_text": "college, chair, watch", "options": ["college (/ˈkɒl.ɪdʒ/)", "chair (/tʃeər/)", "watch (/wɒtʃ/)"], "answer": "college (/ˈkɒl.ɪdʒ/)", "explanation_vi": "Đuôi -ge trong college, large, language, job đọc là /dʒ/."},
            {"prompt": "Cụm từ 'three thousand' có bao nhiêu âm /θ/?", "speak_text": "three thousand", "options": ["2 âm /θ/", "1 âm /θ/", "0 âm /θ/"], "answer": "2 âm /θ/", "explanation_vi": "Cả three /θriː/ và thousand /ˈθaʊ.zənd/ đều mở đầu bằng /θ/."},
        ],
    },
    {
        "id": "pr-03",
        "code": "03",
        "title": "Âm cuối (Ending Sounds) & Đuôi -s/-es, -ed",
        "subtitle": "Final Consonants + 3 Rules for -s/-es and -ed",
        "band_impact": "Sống còn trong Listening (nghe số nhiều/quá khứ) & tránh mất điểm ngữ pháp ở Speaking",
        "goal_vi": "Bật rõ phụ âm cuối để không biến 'like / light / life / line' thành 1 âm giống nhau, và nắm chắc 3 cách đọc đuôi -s/-es và -ed.",
        "rules": [
            {"title": "Luôn bật phụ âm cuối (nhất là /t/, /d/, /k/, /p/, /s/, /z/)", "detail": "Trong tiếng Anh, bỏ âm cuối làm đổi hoàn toàn nghĩa từ: nine (/n/) ≠ night (/t/) ≠ nice (/s/) ≠ knife (/f/)."},
            {"title": "3 cách đọc đuôi -s/-es", "detail": "• /ɪz/: sau /s, z, ʃ, ʒ, tʃ, dʒ/ (buses, watches, prices — thêm 1 âm tiết).\n• /s/: sau âm vô thanh /p, t, k, f, θ/ (books, stops, months).\n• /z/: sau nguyên âm & âm hữu thanh còn lại (cars, plays, rooms)."},
            {"title": "3 cách đọc đuôi -ed", "detail": "• /ɪd/: CHỈ sau /t/ và /d/ (wanted, needed, decided — thêm 1 âm tiết).\n• /t/: sau âm vô thanh /p, k, f, s, ʃ, tʃ/ (worked, watched, stopped).\n• /d/: sau nguyên âm & âm hữu thanh còn lại (played, lived, called)."},
            {"title": "Lỗi kinh điển của người Việt với -ed", "detail": "Không đọc 'worked' thành 'work-kịt', 'stopped' thành 'stop-pịt'! Chỉ thêm âm /ɪd/ khi từ gốc kết thúc bằng âm /t/ hoặc /d/."},
        ],
        "pairs": [
            {"a": "price", "ipa_a": "/praɪs/", "meaning_a": "giá cả (số ít)", "b": "prices", "ipa_b": "/ˈpraɪ.sɪz/", "meaning_b": "giá cả (số nhiều, 2 âm tiết)", "sentence": "Food prices rose sharply last year."},
            {"a": "work", "ipa_a": "/wɜːk/", "meaning_a": "làm việc", "b": "worked", "ipa_b": "/wɜːkt/", "meaning_b": "đã làm việc (1 âm tiết!)", "sentence": "She worked in a hospital for five years."},
            {"a": "need", "ipa_a": "/niːd/", "meaning_a": "cần", "b": "needed", "ipa_b": "/ˈniː.dɪd/", "meaning_b": "đã cần (2 âm tiết)", "sentence": "More buses were needed during rush hour."},
            {"a": "nine", "ipa_a": "/naɪn/", "meaning_a": "số 9", "b": "night", "ipa_b": "/naɪt/", "meaning_b": "ban đêm", "sentence": "The library closes at nine at night."},
            {"a": "book", "ipa_a": "/bʊk/", "meaning_a": "1 quyển sách", "b": "books", "ipa_b": "/bʊks/", "meaning_b": "nhiều sách (/s/)", "sentence": "Students borrow books from the library."},
            {"a": "watch", "ipa_a": "/wɒtʃ/", "meaning_a": "xem", "b": "watched", "ipa_b": "/wɒtʃt/", "meaning_b": "đã xem (/t/)", "sentence": "We watched a documentary about climate change."},
        ],
        "quiz": [
            {"prompt": "Đuôi '-ed' trong từ 'worked' đọc là âm nào?", "speak_text": "worked", "options": ["/t/ (1 âm tiết: /wɜːkt/)", "/ɪd/ (2 âm tiết)", "/d/"], "answer": "/t/ (1 âm tiết: /wɜːkt/)", "explanation_vi": "Âm cuối của work là /k/ (vô thanh) → đọc /t/, KHÔNG thêm âm tiết."},
            {"prompt": "Từ nào đọc đuôi '-ed' thành /ɪd/ (thêm 1 âm tiết)?", "speak_text": "decided, lived, stopped", "options": ["decided (/dɪˈsaɪ.dɪd/)", "lived (/lɪvd/)", "stopped (/stɒpt/)"], "answer": "decided (/dɪˈsaɪ.dɪd/)", "explanation_vi": "decide kết thúc bằng âm /d/ → thêm /ɪd/."},
            {"prompt": "Từ nào đọc đuôi '-s/-es' thành /ɪz/ (thêm 1 âm tiết)?", "speak_text": "classes, students, teachers", "options": ["classes (/ˈklɑː.sɪz/)", "students (/ˈstjuː.dənts/)", "teachers (/ˈtiː.tʃəz/)"], "answer": "classes (/ˈklɑː.sɪz/)", "explanation_vi": "class kết thúc bằng /s/ → classes /ˈklɑː.sɪz/."},
            {"prompt": "Nghe câu và xác định danh từ ở số ít hay số nhiều:", "speak_text": "The courses start in September.", "options": ["Số nhiều: courses (/ˈkɔː.sɪz/)", "Số ít: course (/kɔːs/)", "Không nghe thấy"], "answer": "Số nhiều: courses (/ˈkɔː.sɪz/)", "explanation_vi": "Nghe rõ 2 âm tiết 'cour-ses' và động từ 'start' không có s."},
            {"prompt": "Trong IELTS Listening, thiếu '-s' ở đáp án số nhiều thì sao?", "speak_text": "two hundred dollars", "options": ["Bị tính SAI hoàn toàn câu đó", "Vẫn được nửa điểm", "Giám khảo tự thêm giúp"], "answer": "Bị tính SAI hoàn toàn câu đó", "explanation_vi": "IELTS Listening chấm chính xác tuyệt đối số ít/số nhiều → phải nghe rõ âm cuối /s, z, ɪz/."},
            {"prompt": "Âm cuối của 'months' kết thúc bằng âm nào?", "speak_text": "six months", "options": ["/s/ (vô thanh sau /θ/)", "/ɪz/", "/d/"], "answer": "/s/ (vô thanh sau /θ/)", "explanation_vi": "month kết thúc bằng âm vô thanh /θ/ → thêm s đọc /s/."},
        ],
    },
    {
        "id": "pr-04",
        "code": "04",
        "title": "Trọng âm từ & Trọng âm câu (Stress & Schwa /ə/)",
        "subtitle": "Word Stress Patterns + Sentence Rhythm",
        "band_impact": "Giúp giọng nói có ngữ điệu tự nhiên (Band 5.5–6.0) thay vì đọc đều đều từng chữ",
        "goal_vi": "Nhấn đúng trọng âm các từ học thuật IELTS và biết nhấn từ mang nghĩa (Content words), lướt nhẹ từ chức năng (Function words).",
        "rules": [
            {"title": "Danh/Tính từ 2 âm tiết vs Động từ 2 âm tiết", "detail": "Phần lớn Danh từ/Tính từ 2 âm tiết nhấn âm 1 (PREsent, REcord, INcrease). Động từ 2 âm tiết thường nhấn âm 2 (preSENT, reCORD, inCREASE)."},
            {"title": "Quy tắc vàng các hậu tố học thuật", "detail": "• Nhấn NGAY TRƯỚC hậu tố `-tion, -sion, -ic`: eduCAtion, ecoNOmic, eLECtric.\n• Nhấn CÁCH 1 âm (âm thứ 3 từ cuối) với `-ity, -logy, -graphy`: uniVERsity, techNOlogy, geOGraphy."},
            {"title": "Âm lướt Schwa /ə/ — Bí quyết nghe & nói tự nhiên", "detail": "Âm tiết KHÔNG nhấn trọng âm trong tiếng Anh thường bị lướt nhẹ thành /ə/ (như 'ơ' rất ngắn): about /əˈbaʊt/, computer /kəmˈpjuː.tər/, to /tə/, for /fər/."},
            {"title": "Trọng âm câu (Sentence Stress)", "detail": "Nhấn mạnh vào Danh từ, Động từ chính, Tính từ, Trạng từ, Từ phủ định (NOT/NEVER). Đọc nhanh, nhẹ các từ nối/mạo từ (a, the, in, of, to, and)."},
        ],
        "pairs": [
            {"a": "INcrease (n)", "ipa_a": "/ˈɪŋ.kriːs/", "meaning_a": "sự gia tăng", "b": "inCREASE (v)", "ipa_b": "/ɪnˈkriːs/", "meaning_b": "tăng lên", "sentence": "There was a sharp increase, and prices still increase."},
            {"a": "REcord (n)", "ipa_a": "/ˈrek.ɔːd/", "meaning_a": "kỷ lục / hồ sơ", "b": "reCORD (v)", "ipa_b": "/rɪˈkɔːd/", "meaning_b": "ghi âm / ghi chép", "sentence": "Please record the result in our official record."},
            {"a": "eCONomy", "ipa_a": "/ɪˈkɒn.ə.mi/", "meaning_a": "nền kinh tế (nhấn âm 2)", "b": "ecoNOmic", "ipa_b": "/ˌek.əˈnɒm.ɪk/", "meaning_b": "thuộc kinh tế (nhấn âm 3)", "sentence": "Economic growth helps the national economy."},
            {"a": "DEvelop", "ipa_a": "/dɪˈvel.əp/", "meaning_a": "phát triển (nhấn âm 2)", "b": "deVELopment", "ipa_b": "/dɪˈvel.əp.mənt/", "meaning_b": "sự phát triển (nhấn âm 2)", "sentence": "Rapid urban development changes daily life."},
            {"a": "PHOtograph", "ipa_a": "/ˈfəʊ.tə.ɡrɑːf/", "meaning_a": "bức ảnh (âm 1)", "b": "phoTOgraphy", "ipa_b": "/fəˈtɒɡ.rə.fi/", "meaning_b": "nhiếp ảnh (âm 2)", "sentence": "She studies photography and takes great photographs."},
        ],
        "quiz": [
            {"prompt": "Trọng âm của từ 'information' rơi vào âm tiết thứ mấy?", "speak_text": "information", "options": ["Âm tiết 3: in-for-MA-tion", "Âm tiết 1: IN-for-ma-tion", "Âm tiết 2: in-FOR-ma-tion"], "answer": "Âm tiết 3: in-for-MA-tion", "explanation_vi": "Hậu tố -tion kéo trọng âm về ngay âm tiết đứng trước nó (-MA-)."},
            {"prompt": "Trọng âm của từ 'university' rơi vào âm tiết nào?", "speak_text": "university", "options": ["Âm tiết 3: u-ni-VER-si-ty", "Âm tiết 1: U-ni-ver-si-ty", "Âm tiết 4: u-ni-ver-SI-ty"], "answer": "Âm tiết 3: u-ni-VER-si-ty", "explanation_vi": "Hậu tố -ity kéo trọng âm về âm đứng ngay trước nó: VER."},
            {"prompt": "Trong câu 'I want to BUY a NEW CAR', những từ nào ĐƯỢC NHẤN trọng âm câu?", "speak_text": "I want to buy a new car.", "options": ["want, buy, new, car", "I, to, a", "Chỉ nhấn từ cuối 'car'"], "answer": "want, buy, new, car", "explanation_vi": "Động từ chính, tính từ, danh từ là Content words nên được nhấn rõ; I/to/a là Function words đọc lướt nhẹ."},
            {"prompt": "Khi 'increase' là ĐỘNG TỪ ('Prices will increase'), trọng âm rơi vào đâu?", "speak_text": "Prices will increase next month.", "options": ["Âm tiết 2: in-CREASE", "Âm tiết 1: IN-crease", "Cả hai âm như nhau"], "answer": "Âm tiết 2: in-CREASE", "explanation_vi": "Động từ 2 âm tiết increase nhấn âm 2; danh từ 'an INcrease' nhấn âm 1."},
            {"prompt": "Vì sao người mới học thường không nghe ra từ 'to' hay 'for' trong băng Listening?", "speak_text": "We went to the park for a walk.", "options": ["Vì chúng bị đọc lướt yếu thành /tə/ và /fər/", "Vì người nói bỏ luôn không đọc", "Vì đó là giọng Mỹ"], "answer": "Vì chúng bị đọc lướt yếu thành /tə/ và /fər/", "explanation_vi": "Dạng yếu (weak form) dùng âm schwa /ə/ khiến từ chức năng rất ngắn và nhẹ."},
            {"prompt": "Từ 'environment' nhấn vào âm tiết thứ mấy?", "speak_text": "environment", "options": ["Âm tiết 2: en-VI-ron-ment", "Âm tiết 1: EN-vi-ron-ment", "Âm tiết 3: en-vi-RON-ment"], "answer": "Âm tiết 2: en-VI-ron-ment", "explanation_vi": "/ɪnˈvaɪ.rən.mənt/ nhấn âm 2 ('VI')."},
        ],
    },
    {
        "id": "pr-05",
        "code": "05",
        "title": "Nối âm & Nuốt âm khi nghe (Connected Speech)",
        "subtitle": "Linking, Intrusion & Elision in Natural English",
        "band_impact": "Phá bỏ cảm giác 'nhìn transcript thì dễ mà nghe băng lại không hiểu gì'",
        "goal_vi": "Hiểu 3 hiện tượng nối/nuốt âm phổ biến nhất khiến người bản xứ nói nghe như 'dính chùm' trong IELTS Listening.",
        "rules": [
            {"title": "1. Nối Phụ âm + Nguyên âm (C + V Linking)", "detail": "Khi từ trước kết thúc bằng phụ âm và từ sau mở đầu bằng nguyên âm, người bản xứ nối liền chúng lại:\n• turn it off → tur-ni-toff\n• an apple → a-napple\n• check it out → che-cki-tout."},
            {"title": "2. Nuốt âm /t/ và /d/ giữa 2 phụ âm (Elision)", "detail": "Khi /t/ hoặc /d/ đứng kẹp giữa các phụ âm, người nói thường thả nhẹ hoặc nuốt đi cho mượt:\n• next week → nex(t) week\n• old man → ol(d) man\n• last night → las(t) night."},
            {"title": "3. Đồng hóa /t/ + /j/ → /tʃ/ và /d/ + /j/ → /dʒ/", "detail": "• don't you → don-tʃu\n• would you → wou-dʒu\n• did you → di-dʒu.\nBiết quy tắc này giúp bạn nhận ra câu hỏi rất nhanh trong Listening Part 1 & Part 3!"},
            {"title": "Cách luyện thực tế cho Band 5.0–5.5", "detail": "Bạn KHÔNG cần cố ép nói nối âm phức tạp khi thi Speaking (nói rõ từng từ quan trọng hơn), nhưng BẮT BUỘC phải nhận ra nối âm khi nghe Listening."},
        ],
        "pairs": [
            {"a": "turn it off", "ipa_a": "/tɜː.nɪt.ɒf/", "meaning_a": "tắt nó đi", "b": "put it on", "ipa_b": "/pʊ.tɪt.ɒn/", "meaning_b": "mặc/bật nó lên", "sentence": "Please turn it off before you leave the room."},
            {"a": "first of all", "ipa_a": "/fɜːs.tə.vɔːl/", "meaning_a": "trước hết là", "b": "a lot of", "ipa_b": "/əˈlɒ.təv/", "meaning_b": "rất nhiều", "sentence": "First of all, we have a lot of work today."},
            {"a": "next week", "ipa_a": "/neks wiːk/", "meaning_a": "tuần tới (nuốt /t/)", "b": "last month", "ipa_b": "/lɑːs mʌnθ/", "meaning_b": "tháng trước (nuốt /t/)", "sentence": "The exhibition opens next week after last month's delay."},
            {"a": "would you", "ipa_a": "/ˈwʊ.dʒuː/", "meaning_a": "bạn có muốn...", "b": "did you", "ipa_b": "/ˈdɪ.dʒuː/", "meaning_b": "bạn đã...", "sentence": "Would you like a map? Did you visit the museum?"},
            {"a": "check in", "ipa_a": "/tʃe.kɪn/", "meaning_a": "làm thủ tục nhận phòng", "b": "pick up", "ipa_b": "/pɪ.kʌp/", "meaning_b": "đón / lấy đồ", "sentence": "You can check in at two and pick up your key."},
        ],
        "quiz": [
            {"prompt": "Nghe cụm nối âm và chọn đúng văn bản gốc:", "speak_text": "Can you pick it up at half past eight?", "options": ["pick it up at half past eight", "pig it up at half past eight", "pack it up at half past late"], "answer": "pick it up at half past eight", "explanation_vi": "pick_it_up_at nối liền thành 'pi-ki-tʌ-pæt'."},
            {"prompt": "Cụm 'first of all' khi nói nhanh nghe gần giống âm nào?", "speak_text": "First of all, let's look at the map.", "options": ["firs-tə-vɔːl", "first off wall", "fast of all"], "answer": "firs-tə-vɔːl", "explanation_vi": "first nối với of (/tə/) và of nối với all (/vɔːl/)."},
            {"prompt": "Trong cụm 'next Monday', âm nào thường bị nuốt nhẹ khi nói tự nhiên?", "speak_text": "The class starts next Monday.", "options": ["Âm /t/ cuối từ 'next'", "Âm /n/ đầu từ 'next'", "Âm /m/ đầu từ 'Monday'"], "answer": "Âm /t/ cuối từ 'next'", "explanation_vi": "/t/ kẹp giữa /ks/ và /m/ thường được đọc lướt/nuốt để tốc độ mượt hơn."},
            {"prompt": "Nghe câu hỏi nối âm và chọn câu gốc đúng:", "speak_text": "Would you mind filling in this form?", "options": ["Would you mind filling in this form?", "Wood you find feeling in this farm?", "Could you mind falling in this form?"], "answer": "Would you mind filling in this form?", "explanation_vi": "Would + you nối thành /wʊdʒuː/, filling + in nối âm /ŋɪn/."},
            {"prompt": "Cụm 'half an hour' khi nối âm đọc thế nào?", "speak_text": "The tour lasts half an hour.", "options": ["ha-fə-naʊər (chữ h trong hour câm)", "half an ha-wər", "have an our"], "answer": "ha-fə-naʊər (chữ h trong hour câm)", "explanation_vi": "hour có âm 'h' câm, nên half_an_hour nối mượt với nguyên âm /aʊ/."},
            {"prompt": "Nghe và điền cụm đúng nghĩa 'đăng ký / ghi danh':", "speak_text": "Please sign up at the front desk.", "options": ["sign up (/saɪ.nʌp/)", "side up", "shine up"], "answer": "sign up (/saɪ.nʌp/)", "explanation_vi": "sign (/saɪn/) nối với up thành /saɪ.nʌp/."},
        ],
    },
    {
        "id": "pr-06",
        "code": "06",
        "title": "Mỏ điểm Listening Part 1: Số, Đánh vần & Bẫy tự sửa lời",
        "subtitle": "-teen vs -ty, Phone Numbers, Spelling & Self-Correction Traps",
        "band_impact": "Ăn trọn 8–9/10 câu Part 1 là bệ phóng nhanh nhất để chạm Band 5.0–5.5 Listening!",
        "goal_vi": "Phân biệt chuẩn xác -teen/-ty (13/30, 15/50), nghe đánh vần tên riêng không nhầm chữ cái, và bắt thóp 100% bẫy tự sửa lời của người nói.",
        "rules": [
            {"title": "Phân biệt -teen (13–19) vs -ty (30–90)", "detail": "• -teen: nhấn ÂM 2 và kéo dài âm /iːn/ (thirTEEN /θɜːˈtiːn/, fifTEEN /fɪfˈtiːn/).\n• -ty: nhấn ÂM 1 và đuôi /ti/ rất ngắn gọn (THIRty /ˈθɜː.ti/, FIFty /ˈfɪf.ti/)."},
            {"title": "Số điện thoại, mã bưu chính & số 0", "detail": "• Số 0 trong số điện thoại tiếng Anh-Anh đọc là 'oh' (/əʊ/), đôi khi là 'zero'.\n• Hai số giống nhau đọc 'double' (double seven = 77); ba số đọc 'triple' (triple two = 222)."},
            {"title": "6 nhóm chữ cái dễ nhầm nhất khi đánh vần tên riêng", "detail": "• A /eɪ/ – E /iː/ – I /aɪ/ – R /ɑː/\n• G /dʒiː/ – J /dʒeɪ/\n• B /biː/ – P /piː/ – V /viː/\n• M /em/ – N /en/\n• C /siː/ – S /es/ – X /eks/\n• W /ˈdʌb.əl.juː/ (Double U) – U /juː/."},
            {"title": "Bẫy tự sửa lời (Self-correction Distractor) — ĐẶC SẢN IELTS!", "detail": "Người nói hay đưa thông tin A rồi tự đính chính sang B ngay sau các từ tín hiệu: 'Oh sorry...', 'Actually...', 'Wait, no...', 'It used to be..., but now...', 'I meant...'. Luôn lắng nghe hết cả câu rồi mới chốt đáp án!"},
        ],
        "pairs": [
            {"a": "thirteen (13)", "ipa_a": "/ˌθɜːˈtiːn/", "meaning_a": "nhấn âm 2, dài", "b": "thirty (30)", "ipa_b": "/ˈθɜː.ti/", "meaning_b": "nhấn âm 1, ngắn", "sentence": "The ticket costs thirteen pounds, not thirty."},
            {"a": "fifteen (15)", "ipa_a": "/ˌfɪfˈtiːn/", "meaning_a": "nhấn âm 2", "b": "fifty (50)", "ipa_b": "/ˈfɪf.ti/", "meaning_b": "nhấn âm 1", "sentence": "The bus arrives in fifteen minutes at platform fifty."},
            {"a": "A - E - I", "ipa_a": "/eɪ - iː - aɪ/", "meaning_a": "ba nguyên âm hay nhầm", "b": "G - J", "ipa_b": "/dʒiː - dʒeɪ/", "meaning_b": "G (dʒiː) vs J (dʒeɪ)", "sentence": "My surname is spelled G-A-R-N-E-R."},
            {"a": "double eight", "ipa_a": "88", "meaning_a": "hai số 8 liền nhau", "b": "oh seven", "ipa_b": "07", "meaning_b": "'oh' = số 0", "sentence": "My number is oh seven double eight, four one two."},
        ],
        "quiz": [
            {"prompt": "Nghe kỹ giá vé và chọn con số chính xác:", "speak_text": "The student ticket is fourteen pounds fifty.", "options": ["£14.50", "£40.50", "£14.15"], "answer": "£14.50", "explanation_vi": "fourteen (14) nhấn âm 2; fifty (50) nhấn âm 1."},
            {"prompt": "Nghe số điện thoại và chọn dãy số đúng:", "speak_text": "You can reach me on oh seven nine, double four, two one six.", "options": ["079 44 216", "079 42 216", "075 44 216"], "answer": "079 44 216", "explanation_vi": "oh = 0, double four = 44."},
            {"prompt": "Nghe đánh vần họ (surname) và chọn đáp án đúng:", "speak_text": "My surname is Jepson, that is J-E-P-S-O-N.", "options": ["Jepson", "Gepson", "Jipson"], "answer": "Jepson", "explanation_vi": "J đọc /dʒeɪ/, E đọc /iː/ → J-E-P-S-O-N."},
            {"prompt": "Nghe bẫy tự sửa lời: Cuộc hẹn chuyển sang thứ mấy?", "speak_text": "We originally booked Tuesday, oh sorry, the doctor is away, so let's make it Thursday instead.", "options": ["Thursday", "Tuesday", "Friday"], "answer": "Thursday", "explanation_vi": "Tuesday bị hủy ('originally booked... oh sorry') → chốt Thursday."},
            {"prompt": "Nghe ngày tháng và chọn đúng ngày diễn ra sự kiện:", "speak_text": "The workshop opens on the seventeenth of October.", "options": ["17 October", "70 October", "7 October"], "answer": "17 October", "explanation_vi": "seventeenth = ngày 17 (có đuôi -teenth)."},
            {"prompt": "Nghe bẫy giá tiền: Khách hàng KHÔNG phải hội viên trả bao nhiêu?", "speak_text": "Members pay sixty pounds, while non-members pay eighty-five pounds.", "options": ["£85", "£60", "£58"], "answer": "£85", "explanation_vi": "£60 là bẫy cho Members; Non-members trả £85."},
        ],
    },
]


PART1_DRILLS: list[dict[str, Any]] = [
    # Group 1: -teen / -ty & Numbers (4 drills)
    {"id": "p1d-01", "category": "Số -teen/-ty", "prompt_vi": "Nghe số lượng ghế còn trống và gõ CON SỐ:", "speak_text": "We only have sixteen seats left for Saturday's bus tour.", "answer": "16", "accepted": ["16", "sixteen"], "tip_vi": "sixTEEN nhấn âm 2 (16), không phải SIXty (60)."},
    {"id": "p1d-02", "category": "Số -teen/-ty", "prompt_vi": "Nghe khoảng cách đi bộ (phút) và gõ CON SỐ:", "speak_text": "From the hotel, it takes about forty minutes on foot.", "answer": "40", "accepted": ["40", "forty"], "tip_vi": "FORty nhấn âm 1 ngắn gọn (40), không phải fourTEEN (14)."},
    {"id": "p1d-03", "category": "Số -teen/-ty", "prompt_vi": "Nghe số phòng học và gõ đúng số phòng:", "speak_text": "The beginners' class has moved to Room two nineteen.", "answer": "219", "accepted": ["219", "room 219"], "tip_vi": "two nineteen = 219 (nhấn mạnh âm -teen)."},
    {"id": "p1d-04", "category": "Số -teen/-ty", "prompt_vi": "Nghe tổng số thành viên câu lạc bộ:", "speak_text": "Our cycling club now has one hundred and eighty members.", "answer": "180", "accepted": ["180"], "tip_vi": "one hundred and eighty = 180 (không phải 118)."},

    # Group 2: Phone numbers & Postcodes (4 drills)
    {"id": "p1d-05", "category": "Số điện thoại & Mã", "prompt_vi": "Nghe và gõ chính xác dãy 8 chữ số điện thoại:", "speak_text": "The office phone number is oh two oh, double seven, three one four.", "answer": "02077314", "accepted": ["02077314", "020 77 314", "020 77314"], "tip_vi": "'oh' = 0, 'double seven' = 77."},
    {"id": "p1d-06", "category": "Số điện thoại & Mã", "prompt_vi": "Nghe mã đặt chỗ (Booking Code — chữ và số viết liền):", "speak_text": "Your booking reference is B-G-four-nine-two.", "answer": "BG492", "accepted": ["bg492", "bg 492"], "tip_vi": "B (/biː/) - G (/dʒiː/) - 492."},
    {"id": "p1d-07", "category": "Số điện thoại & Mã", "prompt_vi": "Nghe mã bưu chính (Postcode):", "speak_text": "Our clinic postcode is W-R-three, six-J-P.", "answer": "WR3 6JP", "accepted": ["wr3 6jp", "wr36jp"], "tip_vi": "W-R-3 6-J-P (phân biệt J /dʒeɪ/ với G /dʒiː/)."},
    {"id": "p1d-08", "category": "Số điện thoại & Mã", "prompt_vi": "Nghe số điện thoại có 'triple' (ba số giống nhau):", "speak_text": "Please call oh seven, triple five, eight oh nine.", "answer": "07555809", "accepted": ["07555809", "07 555 809"], "tip_vi": "'triple five' = 555; 'oh' = 0."},

    # Group 3: Dates & Prices (4 drills)
    {"id": "p1d-09", "category": "Ngày tháng & Giá tiền", "prompt_vi": "Nghe ngày khai giảng (ví dụ: 23 June):", "speak_text": "The summer language course begins on the twenty-third of June.", "answer": "23 June", "accepted": ["23 june", "23rd june", "june 23", "june 23rd"], "tip_vi": "twenty-third = 23rd → viết '23 June' là chuẩn và ít sai chính tả nhất."},
    {"id": "p1d-10", "category": "Ngày tháng & Giá tiền", "prompt_vi": "Nghe lệ phí đăng ký (chỉ gõ số tiền, ví dụ 35.50):", "speak_text": "The registration fee is thirty-five pounds fifty.", "answer": "35.50", "accepted": ["35.50", "£35.50", "35.5"], "tip_vi": "thirty-five pounds fifty = £35.50."},
    {"id": "p1d-11", "category": "Ngày tháng & Giá tiền", "prompt_vi": "Nghe giờ đóng cửa vào Chủ nhật (ví dụ 5:30):", "speak_text": "We close at half past five on Sundays.", "answer": "5:30", "accepted": ["5:30", "5.30", "5:30 pm", "5:30pm", "half past five"], "tip_vi": "'half past five' = 5:30."},
    {"id": "p1d-12", "category": "Ngày tháng & Giá tiền", "prompt_vi": "Nghe tiền đặt cọc thuê xe đạp (chỉ gõ con số):", "speak_text": "You'll need to pay a refundable deposit of twenty-five pounds.", "answer": "25", "accepted": ["25", "£25", "25 pounds"], "tip_vi": "deposit = tiền đặt cọc (25)."},

    # Group 4: Spelling Proper Names & Streets (4 drills)
    {"id": "p1d-13", "category": "Đánh vần Tên riêng", "prompt_vi": "Nghe đánh vần họ (Surname) và viết chính xác:", "speak_text": "My surname is Whitaker, that's W-H-I-T-A-K-E-R.", "answer": "Whitaker", "accepted": ["whitaker"], "tip_vi": "Nghe kỹ I (/aɪ/) - A (/eɪ/) - E (/iː/)."},
    {"id": "p1d-14", "category": "Đánh vần Tên riêng", "prompt_vi": "Nghe đánh vần tên con đường (Street name):", "speak_text": "I live at forty-two Cranston Road. That's C-R-A-N-S-T-O-N.", "answer": "Cranston", "accepted": ["cranston", "cranston road"], "tip_vi": "C-R-A-N-S-T-O-N."},
    {"id": "p1d-15", "category": "Đánh vần Tên riêng", "prompt_vi": "Nghe đánh vần tên thị trấn:", "speak_text": "The parcel is going to Marlow, spelled M-A-R-L-O-W.", "answer": "Marlow", "accepted": ["marlow"], "tip_vi": "Chú ý M (/em/) khác N (/en/), và W ở cuối."},
    {"id": "p1d-16", "category": "Đánh vần Tên riêng", "prompt_vi": "Nghe đánh vần tên bác sĩ (có double letter):", "speak_text": "Your appointment is with Doctor Garrick, G-A-double R-I-C-K.", "answer": "Garrick", "accepted": ["garrick", "dr garrick"], "tip_vi": "'double R' = hai chữ R liền nhau (Garrick)."},

    # Group 5: Self-correction Distractors (4 drills)
    {"id": "p1d-17", "category": "Bẫy tự sửa lời", "prompt_vi": "Nghe kỹ bẫy tự sửa lời: Cuối cùng hẹn vào LÚC MẤY GIỜ?", "speak_text": "Let's meet at ten fifteen. Oh wait, my train gets in at ten twenty, so let's make it ten forty-five instead.", "answer": "10:45", "accepted": ["10:45", "10.45", "ten forty-five"], "tip_vi": "10:15 và 10:20 là bẫy! Chốt sau 'so let's make it' là 10:45."},
    {"id": "p1d-18", "category": "Bẫy tự sửa lời", "prompt_vi": "Nghe kỹ: Học viên phải trả bao nhiêu tiền (gõ số)?", "speak_text": "The workshop is ninety pounds, oh sorry, that was last year's price. This year it's seventy-five pounds.", "answer": "75", "accepted": ["75", "£75", "seventy-five"], "tip_vi": "'oh sorry, that was last year's price' loại bỏ £90 → đáp án 75."},
    {"id": "p1d-19", "category": "Bẫy tự sửa lời", "prompt_vi": "Nghe kỹ: Lớp yoga diễn ra vào THỨ MẤY?", "speak_text": "I thought the yoga class was on Monday, didn't it change? Yes, it moved to Wednesday evening.", "answer": "Wednesday", "accepted": ["wednesday", "wednesday evening"], "tip_vi": "Monday chỉ là lịch cũ; câu trả lời 'moved to Wednesday' mới là đáp án."},
    {"id": "p1d-20", "category": "Bẫy tự sửa lời", "prompt_vi": "Nghe kỹ: Khách hàng chọn món ăn chính nào?", "speak_text": "I'll have the roast chicken—actually, no, I had chicken for lunch. I'll take the grilled salmon please.", "answer": "grilled salmon", "accepted": ["grilled salmon", "salmon"], "tip_vi": "'actually, no' là tín hiệu phủ định ngay ý trước ('chicken') → chốt 'grilled salmon'."},
]
