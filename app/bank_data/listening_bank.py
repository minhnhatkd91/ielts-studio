"""16 original IELTS Listening exercises (4 Part 1 + 4 Part 2 + 4 Part 3 + 4 Part 4) with IELTS distractors."""

from __future__ import annotations

from typing import Any

from app.bank_data import vocab as _v

_LISTENINGS: list[dict[str, Any]] = [
    # ---------- PART 1 (Everyday dialogues — highest priority for Band 5.0-6.0!) ----------
    {
        "subtype": "Part 1",
        "payload": {
            "title": "Booking an Evening Pottery Course",
            "part": "Part 1",
            "context_vi": "Một người gọi điện tới trung tâm nghệ thuật để đăng ký lớp làm gốm buổi tối.",
            "dialogue": [
                {"speaker": "Receptionist", "text": "Good morning, Riverside Arts Centre. How can I help you?"},
                {"speaker": "Caller", "text": "Hi, I'm calling about the evening pottery course. Is there still space?"},
                {"speaker": "Receptionist", "text": "Yes, we have places left on the beginners' course. It starts on the fourteenth of March and runs for eight weeks."},
                {"speaker": "Caller", "text": "Great. Is it on Tuesday evenings? I saw that online."},
                {"speaker": "Receptionist", "text": "It used to be on Tuesdays, but this term it's moved to Thursdays, from six thirty to eight thirty."},
                {"speaker": "Caller", "text": "Thursdays work for me. How much does it cost?"},
                {"speaker": "Receptionist", "text": "The full course is one hundred and eighty pounds, or one hundred and fifty for Arts Centre members."},
                {"speaker": "Caller", "text": "I'm not a member, so one eighty then. Do I need to bring anything?"},
                {"speaker": "Receptionist", "text": "All clay and tools are provided. Just bring an apron or an old shirt."},
                {"speaker": "Caller", "text": "OK, please book me in. My surname is Kershaw—that's K-E-R-S-H-A-W."},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "Course start date: ______ March", "options": [], "correct_answer": "14 / 14th / fourteenth", "paraphrase_note_vi": "Nghe 'the fourteenth of March'."},
                {"id": "2", "qtype": "Multiple Choice", "question": "On which day is the class held this term?", "options": ["A. Monday", "B. Tuesday", "C. Thursday", "D. Saturday"], "correct_answer": "C. Thursday", "paraphrase_note_vi": "Bẫy: trước đây thứ Ba ('used to be'), kỳ này chuyển sang thứ Năm."},
                {"id": "3", "qtype": "Gap-fill", "question": "Price for non-members: £______", "options": [], "correct_answer": "180 / one hundred and eighty", "paraphrase_note_vi": "Bẫy: £150 chỉ dành cho hội viên."},
                {"id": "4", "qtype": "Multiple Choice", "question": "What should students bring?", "options": ["A. Clay", "B. Tools", "C. An apron or old shirt", "D. A notebook"], "correct_answer": "C. An apron or old shirt", "paraphrase_note_vi": "Đất sét và dụng cụ được cấp sẵn."},
                {"id": "5", "qtype": "Gap-fill", "question": "Caller's surname: ______", "options": [], "correct_answer": "Kershaw", "paraphrase_note_vi": "Đánh vần K-E-R-S-H-A-W."},
            ],
            "key_vocab": [
                _v("term", "/tɜːm/", "học kỳ", "Classes change each term.", "5.5+"),
                _v("provided", "/prəˈvaɪ.dɪd/", "được cung cấp sẵn", "Tools are provided.", "5.5+"),
                _v("apron", "/ˈeɪ.prən/", "tạp dề", "Wear an apron while cooking.", "5.5+"),
                _v("surname", "/ˈsɜː.neɪm/", "họ (tên)", "Could you spell your surname?", "5.0+"),
            ],
        },
    },
    {
        "subtype": "Part 1",
        "payload": {
            "title": "Joining a Local Swimming Club",
            "part": "Part 1",
            "context_vi": "Một cô gái gọi đến câu lạc bộ bơi địa phương để đăng ký gói hội viên.",
            "dialogue": [
                {"speaker": "Staff", "text": "Hello, Parkview Swimming Club. Tom speaking."},
                {"speaker": "Anna", "text": "Hi Tom, I'd like to ask about monthly membership."},
                {"speaker": "Staff", "text": "Sure! We have a Peak membership for forty-five pounds a month, and an Off-Peak option for thirty-two pounds, which lets you swim between nine a.m. and four p.m."},
                {"speaker": "Anna", "text": "I work from nine to five, so I'll need the Peak membership so I can swim in the evenings."},
                {"speaker": "Staff", "text": "Makes sense. The pool stays open until nine thirty p.m. on weekdays, though on Sundays we close earlier at seven."},
                {"speaker": "Anna", "text": "Do I get free parking?"},
                {"speaker": "Staff", "text": "Members get two hours of free parking. You just register your car number plate at the front desk."},
                {"speaker": "Anna", "text": "Lovely. Can I book a free trial swim for Saturday morning?"},
                {"speaker": "Staff", "text": "Saturday morning is full, I'm afraid, but we have a slot at two fifteen on Saturday afternoon."},
                {"speaker": "Anna", "text": "Two fifteen is great! My name is Anna Bellamy—B-E-L-L-A-M-Y."},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "Monthly fee Anna will pay: £______", "options": [], "correct_answer": "45 / forty-five", "paraphrase_note_vi": "Bẫy: £32 là ngoài giờ cao điểm (9–4h); Anna đi làm nên chọn gói Peak £45."},
                {"id": "2", "qtype": "Gap-fill", "question": "Sunday closing time: ______ p.m.", "options": [], "correct_answer": "7 / seven / 7:00", "paraphrase_note_vi": "Bẫy: 9:30 là ngày thường; Chủ nhật đóng lúc 7 giờ."},
                {"id": "3", "qtype": "Gap-fill", "question": "Free parking for members: ______ hours", "options": [], "correct_answer": "2 / two", "paraphrase_note_vi": "'two hours of free parking'."},
                {"id": "4", "qtype": "Multiple Choice", "question": "When is Anna's trial swim booked?", "options": ["A. Friday evening", "B. Saturday morning", "C. Saturday at 2:15 p.m.", "D. Sunday afternoon"], "correct_answer": "C. Saturday at 2:15 p.m.", "paraphrase_note_vi": "Sáng thứ Bảy đã đầy ('is full') → đổi sang 2:15 chiều thứ Bảy."},
                {"id": "5", "qtype": "Gap-fill", "question": "Anna's surname: ______", "options": [], "correct_answer": "Bellamy", "paraphrase_note_vi": "Đánh vần B-E-L-L-A-M-Y."},
            ],
            "key_vocab": [
                _v("trial", "/ˈtraɪ.əl/", "buổi dùng thử", "The gym offers a free trial.", "5.5+"),
                _v("slot", "/slɒt/", "khung giờ trống", "We have a free slot at 2 p.m.", "6.0+"),
                _v("register", "/ˈredʒ.ɪ.stər/", "đăng ký", "Register your card at reception.", "5.5+"),
                _v("weekdays", "/ˈwiːk.deɪz/", "các ngày trong tuần (T2–T6)", "The bus runs every 10 minutes on weekdays.", "5.0+"),
            ],
        },
    },
    {
        "subtype": "Part 1",
        "payload": {
            "title": "Reporting a Lost Suitcase at the Airport",
            "part": "Part 1",
            "context_vi": "Hành khách báo mất hành lý tại quầy hỗ trợ sân bay.",
            "dialogue": [
                {"speaker": "Agent", "text": "Baggage Assistance, how may I help you?"},
                {"speaker": "Passenger", "text": "Hello, my suitcase didn't come out on the belt from flight BR408 from Amsterdam."},
                {"speaker": "Agent", "text": "I'm sorry to hear that. Let's log a report. What colour and size is the suitcase?"},
                {"speaker": "Passenger", "text": "It's a medium-sized hard-shell case. Dark green—not black—with a bright orange strap around it."},
                {"speaker": "Agent", "text": "Got it. Does it have anything distinctive on the handle?"},
                {"speaker": "Passenger", "text": "Yes, a small leather name tag shaped like an aeroplane."},
                {"speaker": "Agent", "text": "Where are you staying so we can deliver it once it arrives on the next flight?"},
                {"speaker": "Passenger", "text": "At the Harbour Hotel, room three one four. Actually, sorry, they moved me to room three four one."},
                {"speaker": "Agent", "text": "Room three four one. And a contact phone number?"},
                {"speaker": "Passenger", "text": "It's 07700 900412."},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "Flight number: ______", "options": [], "correct_answer": "BR408 / BR 408", "paraphrase_note_vi": "Mã chuyến bay BR408."},
                {"id": "2", "qtype": "Multiple Choice", "question": "What colour is the suitcase?", "options": ["A. Black", "B. Bright orange", "C. Dark green", "D. Blue"], "correct_answer": "C. Dark green", "paraphrase_note_vi": "Bẫy: 'orange' là dây buộc vali, màu vali là 'dark green'."},
                {"id": "3", "qtype": "Gap-fill", "question": "Name tag is made of ______.", "options": [], "correct_answer": "leather", "paraphrase_note_vi": "'a small leather name tag'."},
                {"id": "4", "qtype": "Gap-fill", "question": "Hotel room number: ______", "options": [], "correct_answer": "341 / three four one", "paraphrase_note_vi": "Bẫy tự sửa: nói 314 rồi sửa ngay thành 341!"},
                {"id": "5", "qtype": "Gap-fill", "question": "Phone number: 07700 ______", "options": [], "correct_answer": "900412", "paraphrase_note_vi": "Đọc dãy số điện thoại 900412."},
            ],
            "key_vocab": [
                _v("belt", "/belt/", "băng chuyền hành lý", "Wait at baggage belt 4.", "5.5+"),
                _v("strap", "/stræp/", "dây đai", "Tie a bright strap around your bag.", "5.5+"),
                _v("distinctive", "/dɪˈstɪŋk.tɪv/", "dễ nhận diện, nổi bật", "The building has a distinctive roof.", "6.5+"),
                _v("deliver", "/dɪˈlɪv.ər/", "giao tới", "We will deliver it to your hotel.", "5.5+"),
            ],
        },
    },
    {
        "subtype": "Part 1",
        "payload": {
            "title": "Renting a Bicycle for a Weekend Trip",
            "part": "Part 1",
            "context_vi": "Du khách thuê xe đạp cuối tuần tại cửa hàng cho thuê xe.",
            "dialogue": [
                {"speaker": "Clerk", "text": "Coastline Bike Hire, good morning!"},
                {"speaker": "Sam", "text": "Hi, I'd like to hire two bikes for this weekend—Saturday and Sunday."},
                {"speaker": "Clerk", "text": "Certainly. Standard city bikes are eighteen pounds per day, and electric bikes are thirty pounds per day."},
                {"speaker": "Sam", "text": "Are there many hills on the coastal path?"},
                {"speaker": "Clerk", "text": "The first half is flat, but the road up to the lighthouse is quite steep."},
                {"speaker": "Sam", "text": "In that case, let's take two electric bikes. Do helmets and locks cost extra?"},
                {"speaker": "Clerk", "text": "Helmets and locks are free, and we include a free map. You only pay five pounds extra if you want a child seat."},
                {"speaker": "Sam", "text": "No child seat needed. What time can we pick them up on Saturday?"},
                {"speaker": "Clerk", "text": "Any time after eight thirty a.m., and please bring them back by six p.m. on Sunday. We also take a fifty-pound refundable deposit."},
            ],
            "questions": [
                {"id": "1", "qtype": "Multiple Choice", "question": "Which type of bike does Sam choose?", "options": ["A. City bikes", "B. Electric bikes", "C. Mountain bikes", "D. One of each"], "correct_answer": "B. Electric bikes", "paraphrase_note_vi": "Đường lên ngọn hải đăng dốc nên chọn xe đạp điện."},
                {"id": "2", "qtype": "Gap-fill", "question": "Cost per electric bike per day: £______", "options": [], "correct_answer": "30 / thirty", "paraphrase_note_vi": "Bẫy: £18 là xe thường; xe điện là £30/ngày."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Which item costs extra?", "options": ["A. Helmet", "B. Lock", "C. Map", "D. Child seat"], "correct_answer": "D. Child seat", "paraphrase_note_vi": "Mũ, khóa và bản đồ miễn phí; chỉ ghế trẻ em tính thêm £5."},
                {"id": "4", "qtype": "Gap-fill", "question": "Return deadline on Sunday: ______ p.m.", "options": [], "correct_answer": "6 / six / 6:00", "paraphrase_note_vi": "'bring them back by six p.m. on Sunday'."},
                {"id": "5", "qtype": "Gap-fill", "question": "Refundable deposit required: £______", "options": [], "correct_answer": "50 / fifty", "paraphrase_note_vi": "Tiền cọc hoàn lại £50."},
            ],
            "key_vocab": [
                _v("steep", "/stiːp/", "dốc đứng", "The hill is too steep to cycle.", "5.5+"),
                _v("helmet", "/ˈhel.mət/", "mũ bảo hiểm", "Always wear a helmet.", "5.0+"),
                _v("refundable", "/rɪˈfʌn.də.bəl/", "được hoàn lại", "The deposit is fully refundable.", "6.0+"),
                _v("coastal", "/ˈkəʊ.stəl/", "ven biển", "We walked along the coastal path.", "6.0+"),
            ],
        },
    },
    # ---------- PART 2 (Everyday monologues) ----------
    {
        "subtype": "Part 2",
        "payload": {
            "title": "Welcome Talk at Greenfield Nature Reserve",
            "part": "Part 2",
            "context_vi": "Hướng dẫn viên giới thiệu khu bảo tồn thiên nhiên trước chuyến đi bộ.",
            "dialogue": [
                {"speaker": "Guide", "text": "Good morning, everyone, and welcome to Greenfield Nature Reserve. The reserve covers four hundred hectares and was created in nineteen eighty-seven on the site of an old gravel quarry."},
                {"speaker": "Guide", "text": "Our walk today takes about two hours. We'll follow the lakeside path to the bird hide. Originally we planned to visit the woodland trail too, but it's closed because of fallen trees after last week's storm, so we'll return along the meadow path instead."},
                {"speaker": "Guide", "text": "A few rules: please keep dogs on a lead at all times, as birds nest on the ground. Cycling is allowed only on the main track near the car park. And please don't feed the ducks bread."},
                {"speaker": "Guide", "text": "Finally, the café next to the visitor centre closes at four o'clock, not five as older leaflets say. Let's begin!"},
            ],
            "questions": [
                {"id": "1", "qtype": "Multiple Choice", "question": "What was the site before 1987?", "options": ["A. A farm", "B. A gravel quarry", "C. A forest", "D. A factory"], "correct_answer": "B. A gravel quarry", "paraphrase_note_vi": "'on the site of an old gravel quarry'."},
                {"id": "2", "qtype": "Gap-fill", "question": "Length of today's walk: about ______ hours", "options": [], "correct_answer": "2 / two", "paraphrase_note_vi": "Khoảng 2 tiếng."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Why is the woodland trail closed?", "options": ["A. Too muddy", "B. Nesting birds", "C. Fallen trees after a storm", "D. Roadworks"], "correct_answer": "C. Fallen trees after a storm", "paraphrase_note_vi": "Cây đổ sau cơn bão tuần trước."},
                {"id": "4", "qtype": "Multiple Choice", "question": "Where is cycling permitted?", "options": ["A. Everywhere", "B. Lakeside path", "C. Main track near the car park", "D. Nowhere"], "correct_answer": "C. Main track near the car park", "paraphrase_note_vi": "'only on the main track near the car park'."},
                {"id": "5", "qtype": "Gap-fill", "question": "The café closes at ______ o'clock.", "options": [], "correct_answer": "4 / four", "paraphrase_note_vi": "Bẫy: tờ rơi cũ ghi 5 giờ, thực tế là 4 giờ."},
            ],
            "key_vocab": [
                _v("reserve", "/rɪˈzɜːv/", "khu bảo tồn", "Birds thrive in the nature reserve.", "6.0+"),
                _v("quarry", "/ˈkwɒr.i/", "mỏ đá", "The lake formed in an old quarry.", "7.0+"),
                _v("on a lead", "/ɒn ə liːd/", "dắt chó bằng dây", "Keep dogs on a lead.", "6.0+"),
                _v("leaflet", "/ˈliː.flət/", "tờ rơi", "Read the information leaflet.", "5.5+"),
            ],
        },
    },
    {
        "subtype": "Part 2",
        "payload": {
            "title": "Orientation Tour of a City Museum",
            "part": "Part 2",
            "context_vi": "Nhân viên bảo tàng hướng dẫn khách tham quan các phòng trưng bày và quy định.",
            "dialogue": [
                {"speaker": "Guide", "text": "Welcome to the Harbour City Museum! Before you explore, let me give you a quick layout. On the ground floor, immediately to your left, is the Roman Gallery, famous for its mosaic floor discovered right beneath our high street."},
                {"speaker": "Guide", "text": "Upstairs on the first floor is our Maritime History exhibition, which includes a full-size nineteenth-century fishing boat. Please note that the Contemporary Art Wing on the top floor is closed this week for redecorating."},
                {"speaker": "Guide", "text": "You are welcome to take photos for personal use, as long as you turn off your flash—bright light damages old textiles. Large backpacks must be left in the cloakroom near the entrance; it's completely free."},
                {"speaker": "Guide", "text": "Every afternoon at two thirty there is a twenty-minute talk by a curator in the main hall. Audio guides in eight languages are available at the information desk for three pounds."},
            ],
            "questions": [
                {"id": "1", "qtype": "Multiple Choice", "question": "Where is the Roman Gallery located?", "options": ["A. Ground floor on the left", "B. First floor", "C. Top floor", "D. Basement"], "correct_answer": "A. Ground floor on the left", "paraphrase_note_vi": "'On the ground floor, immediately to your left'."},
                {"id": "2", "qtype": "Multiple Choice", "question": "Why is the Contemporary Art Wing closed this week?", "options": ["A. Staff shortage", "B. Redecorating", "C. Private event", "D. Water leak"], "correct_answer": "B. Redecorating", "paraphrase_note_vi": "'closed this week for redecorating'."},
                {"id": "3", "qtype": "Gap-fill", "question": "Visitors may take photos if they turn off their ______.", "options": [], "correct_answer": "flash", "paraphrase_note_vi": "'as long as you turn off your flash'."},
                {"id": "4", "qtype": "Gap-fill", "question": "The curator's afternoon talk starts at ______.", "options": [], "correct_answer": "2:30 / two thirty / half past two", "paraphrase_note_vi": "Lúc 2:30 chiều (kéo dài 20 phút)."},
                {"id": "5", "qtype": "Gap-fill", "question": "Cost of an audio guide: £______", "options": [], "correct_answer": "3 / three", "paraphrase_note_vi": "Bẫy: tủ gửi đồ miễn phí, còn audio guide giá £3."},
            ],
            "key_vocab": [
                _v("layout", "/ˈleɪ.aʊt/", "bố cục, sơ đồ", "Look at the floor layout.", "6.0+"),
                _v("exhibition", "/ˌek.sɪˈbɪʃ.ən/", "triển lãm", "We visited the art exhibition.", "5.5+"),
                _v("cloakroom", "/ˈkləʊk.ruːm/", "phòng gửi áo/túi xách", "Leave large bags in the cloakroom.", "6.0+"),
                _v("curator", "/kjʊəˈreɪ.tər/", "người phụ trách bảo tàng", "The curator explained the painting.", "7.0+"),
            ],
        },
    },
    {
        "subtype": "Part 2",
        "payload": {
            "title": "Announcement for a Community Fun Run",
            "part": "Part 2",
            "context_vi": "Ban tổ chức phổ biến lộ trình và lưu ý cho giải chạy bộ cộng đồng 5km.",
            "dialogue": [
                {"speaker": "Organiser", "text": "Hello runners, and thanks for joining the Riverfront 5K Fun Run! All money raised today goes towards buying new sports equipment for local primary schools."},
                {"speaker": "Organiser", "text": "Please check your race bib carefully. Warm-up exercises begin near the bandstand at eight forty-five, and the race itself starts promptly at nine fifteen—not nine o'clock as printed on early posters."},
                {"speaker": "Organiser", "text": "The route is completely flat and loops around the north lake twice. There is a water station at the three-kilometre mark, and first-aid volunteers wearing yellow jackets are stationed along the course."},
                {"speaker": "Organiser", "text": "Every finisher will receive a wooden medal and a free banana at the finish line. Friends and family can watch best from the footbridge, where there's a great view of the final sprint."},
            ],
            "questions": [
                {"id": "1", "qtype": "Multiple Choice", "question": "What will the money raised today buy?", "options": ["A. Hospital beds", "B. Sports equipment for primary schools", "C. Park benches", "D. New roads"], "correct_answer": "B. Sports equipment for primary schools", "paraphrase_note_vi": "'buying new sports equipment for local primary schools'."},
                {"id": "2", "qtype": "Gap-fill", "question": "Actual race start time: ______", "options": [], "correct_answer": "9:15 / nine fifteen", "paraphrase_note_vi": "Bẫy: poster cũ ghi 9:00, thực tế bắt đầu lúc 9:15!"},
                {"id": "3", "qtype": "Gap-fill", "question": "Water station location: at the ______-kilometre mark", "options": [], "correct_answer": "3 / three", "paraphrase_note_vi": "Mốc 3 km."},
                {"id": "4", "qtype": "Gap-fill", "question": "First-aid volunteers wear ______ jackets.", "options": [], "correct_answer": "yellow", "paraphrase_note_vi": "Áo khoác màu vàng."},
                {"id": "5", "qtype": "Multiple Choice", "question": "Where is the best spot for spectators to watch the finish?", "options": ["A. The car park", "B. The footbridge", "C. The café", "D. The start line"], "correct_answer": "B. The footbridge", "paraphrase_note_vi": "'watch best from the footbridge'."},
            ],
            "key_vocab": [
                _v("raise money", "/reɪz ˈmʌn.i/", "gây quỹ", "The run raises money for schools.", "5.5+"),
                _v("promptly", "/ˈprɒmpt.li/", "đúng giờ, ngay lập tức", "The show begins promptly at 8.", "6.0+"),
                _v("route", "/ruːt/", "lộ trình", "The route is flat and safe.", "5.5+"),
                _v("volunteer", "/ˌvɒl.ənˈtɪər/", "tình nguyện viên", "Volunteers handed out water.", "5.5+"),
            ],
        },
    },
    {
        "subtype": "Part 2",
        "payload": {
            "title": "Introduction to a City Farmers' Market",
            "part": "Part 2",
            "context_vi": "Người quản lý chợ nông sản giới thiệu về lịch họp chợ và các gian hàng.",
            "dialogue": [
                {"speaker": "Manager", "text": "Good morning and welcome to Old Town Farmers' Market! We operate every Saturday from eight a.m. to two p.m., rain or shine. Everything sold here is grown or produced within fifty miles of the city."},
                {"speaker": "Manager", "text": "We have forty-two stalls this week. Along the west side you'll find organic vegetables, honey and fresh sourdough bread. On the east side, local cooks serve hot street food, including vegan curries and wood-fired pizza."},
                {"speaker": "Manager", "text": "Most stalls accept contactless cards now, though two flower sellers still prefer cash. To cut plastic waste, we don't hand out disposable carrier bags—if you forgot your own bag, reusable cotton totes are sold at the central tent for two pounds."},
                {"speaker": "Manager", "text": "Don't miss our free cooking demonstration at eleven thirty, where chef Maya Lin will show three quick ways to use seasonal root vegetables."},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "All products come from within ______ miles of the city.", "options": [], "correct_answer": "50 / fifty", "paraphrase_note_vi": "Trong bán kính 50 dặm."},
                {"id": "2", "qtype": "Gap-fill", "question": "Total stalls this week: ______", "options": [], "correct_answer": "42 / forty-two", "paraphrase_note_vi": "42 gian hàng."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Which sellers still prefer cash?", "options": ["A. Bread bakers", "B. Two flower sellers", "C. Pizza stalls", "D. Honey farmers"], "correct_answer": "B. Two flower sellers", "paraphrase_note_vi": "'two flower sellers still prefer cash'."},
                {"id": "4", "qtype": "Gap-fill", "question": "Reusable cotton bags cost £______.", "options": [], "correct_answer": "2 / two", "paraphrase_note_vi": "Túi vải cotton giá £2."},
                {"id": "5", "qtype": "Gap-fill", "question": "Free cooking demonstration time: ______", "options": [], "correct_answer": "11:30 / eleven thirty / half past eleven", "paraphrase_note_vi": "Lúc 11 giờ 30."},
            ],
            "key_vocab": [
                _v("organic", "/ɔːˈɡæn.ɪk/", "hữu cơ", "She buys organic fruit.", "5.5+"),
                _v("disposable", "/dɪˈspəʊ.zə.bəl/", "dùng một lần", "Avoid disposable plastic bags.", "6.0+"),
                _v("reusable", "/ˌriːˈjuː.zə.bəl/", "tái sử dụng được", "Bring a reusable water bottle.", "6.0+"),
                _v("seasonal", "/ˈsiː.zən.əl/", "theo mùa", "Seasonal vegetables taste fresher.", "6.0+"),
            ],
        },
    },
    # ---------- PART 3 (Academic discussions) ----------
    {
        "subtype": "Part 3",
        "payload": {
            "title": "Planning a Research Project on Food Waste",
            "part": "Part 3",
            "context_vi": "Hai sinh viên Ella và Marcus thảo luận kế hoạch dự án nghiên cứu lãng phí thực phẩm.",
            "dialogue": [
                {"speaker": "Ella", "text": "So, Marcus, have you decided our research topic?"},
                {"speaker": "Marcus", "text": "I was thinking about food waste in the university canteen. Around a third of prepared food there is thrown away."},
                {"speaker": "Ella", "text": "How would we collect data?"},
                {"speaker": "Marcus", "text": "The catering manager said we could weigh the waste after lunch for two weeks."},
                {"speaker": "Ella", "text": "Two weeks seems short. Three weeks would give more reliable results, especially with a public holiday."},
                {"speaker": "Marcus", "text": "Good point—three weeks then. Should we also use a questionnaire?"},
                {"speaker": "Ella", "text": "Questionnaires get a low response rate. Interviews give deeper answers, even with just fifteen students."},
                {"speaker": "Marcus", "text": "Interviews take longer to analyse. Let's use both: a short online questionnaire plus a few interviews."},
                {"speaker": "Ella", "text": "Sensible! And Dr Patel wants the presentation by the end of May, right?"},
                {"speaker": "Marcus", "text": "Actually she moved the deadline to the second of June because of exam timetables."},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "About a ______ of canteen food is thrown away.", "options": [], "correct_answer": "third", "paraphrase_note_vi": "'around a third'."},
                {"id": "2", "qtype": "Multiple Choice", "question": "How long will they weigh food waste?", "options": ["A. 1 week", "B. 2 weeks", "C. 3 weeks", "D. 1 month"], "correct_answer": "C. 3 weeks", "paraphrase_note_vi": "Bẫy: ban đầu nói 2 tuần, sau chốt 3 tuần."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Why does Ella like interviews?", "options": ["A. Faster", "B. Deeper answers", "C. Cheaper", "D. Required by tutor"], "correct_answer": "B. Deeper answers", "paraphrase_note_vi": "'Interviews give deeper answers'."},
                {"id": "4", "qtype": "Multiple Choice", "question": "Which research method do they choose?", "options": ["A. Questionnaire only", "B. Interviews only", "C. Both", "D. Observation"], "correct_answer": "C. Both", "paraphrase_note_vi": "'Let's use both'."},
                {"id": "5", "qtype": "Gap-fill", "question": "New presentation deadline: ______ June", "options": [], "correct_answer": "2 / 2nd / second", "paraphrase_note_vi": "Bẫy: cuối tháng 5 là hạn cũ; hạn mới là 2/6."},
            ],
            "key_vocab": [
                _v("reliable", "/rɪˈlaɪ.ə.bəl/", "đáng tin cậy", "We need reliable data.", "6.0+"),
                _v("response rate", "/rɪˈspɒns reɪt/", "tỷ lệ phản hồi", "Short surveys get a higher response rate.", "6.5+"),
                _v("analyse", "/ˈæn.əl.aɪz/", "phân tích", "Analyse the results carefully.", "6.0+"),
                _v("deadline", "/ˈded.laɪn/", "hạn chót", "Never miss your assignment deadline.", "5.5+"),
            ],
        },
    },
    {
        "subtype": "Part 3",
        "payload": {
            "title": "Preparing a Presentation on Renewable Energy",
            "part": "Part 3",
            "context_vi": "Hai sinh viên Linh và Ben phân chia công việc cho bài thuyết trình về năng lượng tái tạo.",
            "dialogue": [
                {"speaker": "Linh", "text": "Ben, our renewable energy presentation is next Thursday. How should we split the sections?"},
                {"speaker": "Ben", "text": "We have twelve minutes total. I'd like to cover wind power, since I already found great case studies from Denmark."},
                {"speaker": "Linh", "text": "Fine by me! I'll take solar energy, and we can both handle the conclusion on battery storage."},
                {"speaker": "Ben", "text": "Should we include nuclear power too?"},
                {"speaker": "Linh", "text": "No, our tutor specifically said to focus only on wind and solar so we don't run out of time."},
                {"speaker": "Ben", "text": "Right, good catch. For visuals, I was thinking of putting lots of statistics on each slide."},
                {"speaker": "Linh", "text": "Honestly, crowded slides make the audience stop listening. Let's use simple graphs and keep text to three bullet points per slide."},
                {"speaker": "Ben", "text": "Agreed. Let's meet in the library on Tuesday at four p.m. to rehearse."},
                {"speaker": "Linh", "text": "I have a lab until four thirty. Could we do five p.m. instead?"},
                {"speaker": "Ben", "text": "Five p.m. on Tuesday it is!"},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "Total length of presentation: ______ minutes", "options": [], "correct_answer": "12 / twelve", "paraphrase_note_vi": "12 phút tổng cộng."},
                {"id": "2", "qtype": "Multiple Choice", "question": "Which topic will Linh present?", "options": ["A. Wind power", "B. Solar energy", "C. Nuclear power", "D. Hydro power"], "correct_answer": "B. Solar energy", "paraphrase_note_vi": "Ben làm wind power, Linh làm solar energy; nuclear bị loại."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Why do they leave out nuclear power?", "options": ["A. Too boring", "B. No data available", "C. The tutor told them to focus only on wind and solar", "D. Ben disagreed"], "correct_answer": "C. The tutor told them to focus only on wind and solar", "paraphrase_note_vi": "Giảng viên yêu cầu chỉ tập trung gió & mặt trời."},
                {"id": "4", "qtype": "Gap-fill", "question": "Maximum bullet points per slide: ______", "options": [], "correct_answer": "3 / three", "paraphrase_note_vi": "Tối đa 3 gạch đầu dòng mỗi slide."},
                {"id": "5", "qtype": "Gap-fill", "question": "Rehearsal time on Tuesday: ______ p.m.", "options": [], "correct_answer": "5 / five / 5:00", "paraphrase_note_vi": "Bẫy: Ben đề nghị 4h nhưng Linh bận đến 4:30 → chốt 5h."},
            ],
            "key_vocab": [
                _v("case study", "/ˈkeɪs ˌstʌd.i/", "nghiên cứu tình huống", "Include a real case study.", "6.0+"),
                _v("storage", "/ˈstɔː.rɪdʒ/", "sự lưu trữ", "Battery storage solves peak demand.", "6.0+"),
                _v("rehearse", "/rɪˈhɜːs/", "tập dượt", "Rehearse your speech aloud.", "6.0+"),
                _v("visuals", "/ˈvɪʒ.u.əlz/", "hình ảnh minh họa", "Clear visuals keep listeners engaged.", "6.0+"),
            ],
        },
    },
    {
        "subtype": "Part 3",
        "payload": {
            "title": "Feedback on a First-Year Geography Essay",
            "part": "Part 3",
            "context_vi": "Giảng viên góp ý cho sinh viên về bản nháp bài luận Địa lý đô thị.",
            "dialogue": [
                {"speaker": "Tutor", "text": "Come in, David. I've read your draft essay on urban flooding. Overall, your introduction is very clear and your case study of Rotterdam is well chosen."},
                {"speaker": "David", "text": "Thanks! I was worried my word count was a bit short."},
                {"speaker": "Tutor", "text": "Actually, at two thousand one hundred words it's slightly over the two-thousand-word limit, so trim some repetition in paragraph three."},
                {"speaker": "David", "text": "Got it. What about my sources?"},
                {"speaker": "Tutor", "text": "You relied heavily on news articles and blogs. Try replacing at least four of them with peer-reviewed journal articles from the library database."},
                {"speaker": "David", "text": "Should I add more maps?"},
                {"speaker": "Tutor", "text": "One clear rainfall map is plenty—don't clutter the essay. The main weakness is your conclusion: you introduced a brand-new topic about river tourism right at the end. Keep the conclusion focused on summarising your main arguments."},
            ],
            "questions": [
                {"id": "1", "qtype": "Multiple Choice", "question": "What does the tutor praise about David's draft?", "options": ["A. His conclusion", "B. His introduction and Rotterdam case study", "C. His blogs", "D. His maps"], "correct_answer": "B. His introduction and Rotterdam case study", "paraphrase_note_vi": "Khen mở bài rõ và ví dụ Rotterdam hay."},
                {"id": "2", "qtype": "Gap-fill", "question": "Word limit for the essay: ______ words", "options": [], "correct_answer": "2000 / 2,000 / two thousand", "paraphrase_note_vi": "Bẫy: bài David dài 2,100 từ (vượt giới hạn 2,000 từ)."},
                {"id": "3", "qtype": "Multiple Choice", "question": "How should David improve his sources?", "options": ["A. Use more blogs", "B. Replace at least four with journal articles", "C. Delete all references", "D. Interview friends"], "correct_answer": "B. Replace at least four with journal articles", "paraphrase_note_vi": "Thay blog/báo mạng bằng bài báo khoa học (journal articles)."},
                {"id": "4", "qtype": "Gap-fill", "question": "How many rainfall maps does the tutor advise? ______", "options": [], "correct_answer": "1 / one", "paraphrase_note_vi": "'One clear rainfall map is plenty'."},
                {"id": "5", "qtype": "Multiple Choice", "question": "What is the main mistake in David's conclusion?", "options": ["A. Too short", "B. Spelling errors", "C. Introducing a brand-new topic at the end", "D. Missing title"], "correct_answer": "C. Introducing a brand-new topic at the end", "paraphrase_note_vi": "Đưa chủ đề mới về du lịch sông ngay trong kết bài (lỗi kinh điển!)."},
            ],
            "key_vocab": [
                _v("draft", "/drɑːft/", "bản nháp", "Always review your first draft.", "5.5+"),
                _v("repetition", "/ˌrep.ɪˈtɪʃ.ən/", "sự lặp lại", "Cut unnecessary repetition.", "6.0+"),
                _v("rely on", "/rɪˈlaɪ ɒn/", "dựa vào", "Do not rely solely on blogs.", "6.0+"),
                _v("clutter", "/ˈklʌt.ər/", "làm rối mắt", "Don't clutter slides with text.", "6.5+"),
            ],
        },
    },
    {
        "subtype": "Part 3",
        "payload": {
            "title": "Choosing Elective Modules for Next Semester",
            "part": "Part 3",
            "context_vi": "Hai sinh viên Maya và Kevin trao đổi chọn môn tự chọn cho học kỳ tới.",
            "dialogue": [
                {"speaker": "Maya", "text": "Kevin, have you picked your two elective modules yet? Registration closes this Friday."},
                {"speaker": "Kevin", "text": "I'm definitely taking Data Visualisation. Everyone says Professor Chen explains charts clearly, and there's no final exam—it's assessed entirely through coursework."},
                {"speaker": "Maya", "text": "That sounds ideal! I prefer coursework to exams too. What about your second module?"},
                {"speaker": "Kevin", "text": "I'm torn between Digital Marketing and Business Ethics. Marketing sounds useful, but the lecture is at eight thirty on Monday morning."},
                {"speaker": "Maya", "text": "Ouch! I took Business Ethics last year—the readings are quite long, but the weekly debates were genuinely fun."},
                {"speaker": "Kevin", "text": "Okay, you've convinced me—Business Ethics it is. What are you taking?"},
                {"speaker": "Maya", "text": "I wanted Creative Writing, but it's already full, so I signed up for Introduction to Psychology instead."},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "Module registration closes on ______.", "options": [], "correct_answer": "Friday", "paraphrase_note_vi": "Thứ Sáu tuần này."},
                {"id": "2", "qtype": "Multiple Choice", "question": "How is Data Visualisation assessed?", "options": ["A. Written exam only", "B. Coursework only", "C. Oral test", "D. Group video"], "correct_answer": "B. Coursework only", "paraphrase_note_vi": "'assessed entirely through coursework'."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Why does Kevin decide against Digital Marketing?", "options": ["A. Too expensive", "B. Early Monday morning lecture", "C. Too much reading", "D. Class is full"], "correct_answer": "B. Early Monday morning lecture", "paraphrase_note_vi": "Lớp lúc 8:30 sáng thứ Hai quá sớm."},
                {"id": "4", "qtype": "Multiple Choice", "question": "What did Maya enjoy most about Business Ethics?", "options": ["A. Short readings", "B. Weekly debates", "C. Field trips", "D. Easy exams"], "correct_answer": "B. Weekly debates", "paraphrase_note_vi": "'the weekly debates were genuinely fun'."},
                {"id": "5", "qtype": "Gap-fill", "question": "Maya signed up for Introduction to ______.", "options": [], "correct_answer": "Psychology", "paraphrase_note_vi": "Bẫy: Creative Writing đã kín chỗ → chuyển sang Psychology."},
            ],
            "key_vocab": [
                _v("elective", "/ɪˈlek.tɪv/", "môn tự chọn", "Choose two elective modules.", "6.5+"),
                _v("assess", "/əˈses/", "đánh giá, chấm điểm", "The course is assessed by essays.", "6.0+"),
                _v("torn between", "/tɔːn bɪˈtwiːn/", "phân vân giữa hai lựa chọn", "I'm torn between two cities.", "6.5+"),
                _v("convince", "/kənˈvɪns/", "thuyết phục", "She convinced me to join.", "5.5+"),
            ],
        },
    },
    # ---------- PART 4 (Short academic lectures) ----------
    {
        "subtype": "Part 4",
        "payload": {
            "title": "Lecture: The History of the Pencil",
            "part": "Part 4",
            "context_vi": "Bài giảng đại học ngắn về lịch sử phát minh chiếc bút chì.",
            "dialogue": [
                {"speaker": "Lecturer", "text": "Today let's explore an everyday object: the pencil. The story begins in the fifteen sixties in Borrowdale, northern England, where pure graphite was discovered. Locals first used it to mark their sheep. People thought it was lead, even though pencils have never contained lead."},
                {"speaker": "Lecturer", "text": "In seventeen ninety-five, French officer Nicolas-Jacques Conté mixed powdered graphite with clay and baked it in a kiln. Changing the amount of clay allowed makers to produce harder or softer pencils."},
                {"speaker": "Lecturer", "text": "In the nineteenth century, American pencils were often painted yellow to suggest luxury. The attached rubber eraser was patented in eighteen fifty-eight. Even astronauts use pencils because they work at any angle."},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "Graphite was discovered in Borrowdale in the ______.", "options": [], "correct_answer": "1560s / fifteen sixties", "paraphrase_note_vi": "'the fifteen sixties' = 1560s."},
                {"id": "2", "qtype": "Multiple Choice", "question": "What did local people first use graphite for?", "options": ["A. Letters", "B. Marking sheep", "C. Building", "D. Cooking"], "correct_answer": "B. Marking sheep", "paraphrase_note_vi": "Đánh dấu đàn cừu."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Why was Conté's clay mixture important?", "options": ["A. It added lead", "B. It controlled pencil hardness", "C. It painted wood", "D. It erased mistakes"], "correct_answer": "B. It controlled pencil hardness", "paraphrase_note_vi": "Thay đổi tỷ lệ đất sét giúp bút cứng hoặc mềm hơn."},
                {"id": "4", "qtype": "Gap-fill", "question": "American pencils were often painted ______.", "options": [], "correct_answer": "yellow", "paraphrase_note_vi": "Màu vàng tượng trưng sự sang trọng."},
                {"id": "5", "qtype": "Gap-fill", "question": "The attached eraser was patented in ______.", "options": [], "correct_answer": "1858 / eighteen fifty-eight", "paraphrase_note_vi": "Năm 1858."},
            ],
            "key_vocab": [
                _v("graphite", "/ˈɡræf.aɪt/", "than chì", "Pencil cores are made of graphite.", "6.5+"),
                _v("proportion", "/prəˈpɔː.ʃən/", "tỷ lệ", "Change the proportion of clay.", "6.5+"),
                _v("patent", "/ˈpæt.ənt/", "cấp bằng sáng chế", "The invention was patented in 1858.", "6.5+"),
                _v("angle", "/ˈæŋ.ɡəl/", "góc độ", "Pencils write at any angle.", "5.5+"),
            ],
        },
    },
    {
        "subtype": "Part 4",
        "payload": {
            "title": "Lecture: How Bamboo Became a Modern Building Material",
            "part": "Part 4",
            "context_vi": "Bài giảng kiến trúc về vật liệu tre hiện đại trong xây dựng bền vững.",
            "dialogue": [
                {"speaker": "Lecturer", "text": "Although many people think of bamboo as a tree, botanically it is actually a giant grass. Some species grow up to ninety centimetres in a single day, reaching maturity in just three to five years—compared with thirty years or more for hardwood trees like oak."},
                {"speaker": "Lecturer", "text": "For engineers, bamboo's big appeal is its strength-to-weight ratio. Its hollow structure makes it remarkably flexible, which is why bamboo houses often survive earthquakes better than rigid brick buildings."},
                {"speaker": "Lecturer", "text": "In the past, raw bamboo rotted quickly or attracted insects. Modern treatment using natural borax salt solves this problem, extending its lifespan to over thirty years. Today, architects in Vietnam, Colombia and Indonesia use engineered bamboo to build schools, bridges and even airport roofs."},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "Botanically, bamboo is a giant ______.", "options": [], "correct_answer": "grass", "paraphrase_note_vi": "Bẫy: nhiều người tưởng là cây gỗ (tree), thực chất là cỏ khổng lồ (grass)."},
                {"id": "2", "qtype": "Gap-fill", "question": "Bamboo reaches maturity in three to ______ years.", "options": [], "correct_answer": "5 / five", "paraphrase_note_vi": "3 đến 5 năm (so với 30 năm của gỗ sồi)."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Why do bamboo houses perform well in earthquakes?", "options": ["A. They are very heavy", "B. Bamboo is hollow and flexible", "C. They have metal roofs", "D. They are underground"], "correct_answer": "B. Bamboo is hollow and flexible", "paraphrase_note_vi": "Cấu trúc rỗng và dẻo dai chịu rung chấn tốt."},
                {"id": "4", "qtype": "Gap-fill", "question": "Natural ______ salt is used to protect bamboo from insects.", "options": [], "correct_answer": "borax", "paraphrase_note_vi": "Muối borax tự nhiên."},
                {"id": "5", "qtype": "Multiple Choice", "question": "Which three countries are mentioned as using engineered bamboo?", "options": ["A. Vietnam, Colombia, Indonesia", "B. Japan, France, Brazil", "C. India, Spain, Egypt", "D. Canada, Thailand, Peru"], "correct_answer": "A. Vietnam, Colombia, Indonesia", "paraphrase_note_vi": "Việt Nam, Colombia và Indonesia."},
            ],
            "key_vocab": [
                _v("maturity", "/məˈtʃʊə.rə.ti/", "độ trưởng thành", "Bamboo reaches maturity quickly.", "6.5+"),
                _v("flexible", "/ˈflek.sə.bəl/", "linh hoạt, dẻo dai", "Flexible materials survive shaking.", "5.5+"),
                _v("rigid", "/ˈrɪdʒ.ɪd/", "cứng nhắc", "Rigid concrete cracks easily.", "6.5+"),
                _v("lifespan", "/ˈlaɪf.spæn/", "tuổi thọ", "Treatment increases its lifespan.", "6.5+"),
            ],
        },
    },
    {
        "subtype": "Part 4",
        "payload": {
            "title": "Lecture: The Invention of Brailled Books",
            "part": "Part 4",
            "context_vi": "Bài giảng lịch sử về hệ thống chữ nổi Braille dành cho người khiếm thị.",
            "dialogue": [
                {"speaker": "Lecturer", "text": "Before the nineteenth century, books for blind readers used large raised Latin letters, which were slow to feel and impossible for blind people to write themselves. Everything changed thanks to a French boy named Louis Braille, who lost his sight at age three after an accident in his father's leather workshop."},
                {"speaker": "Lecturer", "text": "While studying at a school in Paris, Braille learned about a military code of twelve raised dots invented so soldiers could read orders in the dark. He realised twelve dots were too big to fit under one fingertip, so at just fifteen years old he simplified the system into six dots arranged in two columns."},
                {"speaker": "Lecturer", "text": "Initially, teachers rejected the code because sighted instructors found it unfamiliar. Yet students loved how fast they could read and write with it. Today, Braille has been adapted for almost every written language as well as music and mathematics."},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "Louis Braille lost his sight at age ______.", "options": [], "correct_answer": "3 / three", "paraphrase_note_vi": "Mất thị lực năm 3 tuổi."},
                {"id": "2", "qtype": "Multiple Choice", "question": "Why was the original 12-dot military code invented?", "options": ["A. For school exams", "B. So soldiers could read messages in the dark", "C. For music sheets", "D. For sailors"], "correct_answer": "B. So soldiers could read messages in the dark", "paraphrase_note_vi": "Để binh lính đọc mật lệnh trong bóng tối."},
                {"id": "3", "qtype": "Gap-fill", "question": "Braille simplified the system to ______ raised dots.", "options": [], "correct_answer": "6 / six", "paraphrase_note_vi": "Rút gọn từ 12 chấm xuống 6 chấm vừa 1 đầu ngón tay."},
                {"id": "4", "qtype": "Multiple Choice", "question": "Why did teachers initially reject the Braille code?", "options": ["A. It was too expensive", "B. Sighted teachers were unfamiliar with it", "C. Students disliked it", "D. Paper tore easily"], "correct_answer": "B. Sighted teachers were unfamiliar with it", "paraphrase_note_vi": "Giáo viên sáng mắt thấy xa lạ nên phản đối ban đầu."},
                {"id": "5", "qtype": "Gap-fill", "question": "Besides languages, Braille is used for music and ______.", "options": [], "correct_answer": "mathematics / maths", "paraphrase_note_vi": "Âm nhạc và toán học."},
            ],
            "key_vocab": [
                _v("simplify", "/ˈsɪm.plɪ.faɪ/", "đơn giản hóa", "He simplified the complex system.", "6.0+"),
                _v("reject", "/rɪˈdʒekt/", "từ chối, bác bỏ", "At first, critics rejected the idea.", "6.0+"),
                _v("adapt", "/əˈdæpt/", "chuyển thể, điều chỉnh cho phù hợp", "The method was adapted worldwide.", "6.0+"),
                _v("unfamiliar", "/ˌʌn.fəˈmɪl.i.ər/", "xa lạ, chưa quen", "Don't panic over unfamiliar words.", "5.5+"),
            ],
        },
    },
    {
        "subtype": "Part 4",
        "payload": {
            "title": "Lecture: How Migratory Birds Navigate",
            "part": "Part 4",
            "context_vi": "Bài giảng sinh học giải thích cách chim di cư định hướng hàng nghìn kilomet.",
            "dialogue": [
                {"speaker": "Lecturer", "text": "Every autumn, billions of birds fly thousands of kilometres to warmer climates—and return to the exact same nesting spot the following spring. How do they navigate without maps or GPS?"},
                {"speaker": "Lecturer", "text": "Research shows birds rely on a combination of cues. Daytime travellers use the position of the sun together with an internal body clock, while night-flying songbirds steer by patterns of stars rotating around the North Star."},
                {"speaker": "Lecturer", "text": "Even more remarkably, many species possess a built-in magnetic compass that detects Earth's magnetic field, allowing them to stay on course under thick clouds. Unfortunately, bright city lights at night confuse young migratory birds, which is why conservation groups urge tall buildings to dim lights during peak migration months."},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "Daytime migrating birds navigate using the ______ and an internal clock.", "options": [], "correct_answer": "sun", "paraphrase_note_vi": "Chim bay ban ngày dùng mặt trời ('position of the sun')."},
                {"id": "2", "qtype": "Gap-fill", "question": "Night-flying songbirds steer using stars around the ______ Star.", "options": [], "correct_answer": "North", "paraphrase_note_vi": "Sao Bắc Đẩu ('North Star')."},
                {"id": "3", "qtype": "Multiple Choice", "question": "What helps birds stay on course when the sky is covered by thick clouds?", "options": ["A. Ocean waves", "B. A built-in magnetic compass", "C. Wind noise", "D. Mountains"], "correct_answer": "B. A built-in magnetic compass", "paraphrase_note_vi": "La bàn từ trường tự nhiên cảm nhận từ trường Trái Đất."},
                {"id": "4", "qtype": "Multiple Choice", "question": "What human factor confuses young migratory birds at night?", "options": ["A. Aeroplanes", "B. Bright city lights", "C. Bridges", "D. Boats"], "correct_answer": "B. Bright city lights", "paraphrase_note_vi": "Ánh đèn sáng từ các tòa nhà thành phố."},
                {"id": "5", "qtype": "Gap-fill", "question": "Conservation groups urge tall buildings to ______ lights during migration.", "options": [], "correct_answer": "dim", "paraphrase_note_vi": "Giảm/làm mờ ánh đèn ('dim lights')."},
            ],
            "key_vocab": [
                _v("navigate", "/ˈnæv.ɪ.ɡeɪt/", "định hướng, dẫn đường", "Sailors used stars to navigate.", "6.5+"),
                _v("steer", "/stɪər/", "lái hướng đi", "Birds steer by star patterns.", "6.5+"),
                _v("remarkable", "/rɪˈmɑː.kə.bəl/", "đáng kinh ngạc", "Their memory is remarkable.", "6.0+"),
                _v("dim", "/dɪm/", "làm mờ, giảm độ sáng", "Dim the lights before bedtime.", "6.0+"),
            ],
        },
    },
]


def build_listening_items() -> list[dict[str, Any]]:
    from app.bank_data.listening_endurance_bank import EXTENDED_LISTENINGS

    items: list[dict[str, Any]] = []
    for idx, entry in enumerate(_LISTENINGS, start=1):
        payload = dict(entry["payload"])
        q_count = len(payload.get("questions") or [])
        payload.setdefault("level", "Level 1")
        payload.setdefault("level_label", f"Level 1 · Nền tảng ({q_count} câu · {entry['subtype']})")
        items.append(
            {
                "seed_key": f"l-{idx:02d}",
                "skill": "listening",
                "subtype": entry["subtype"],
                "payload": payload,
            }
        )

    for entry in EXTENDED_LISTENINGS:
        payload = dict(entry["payload"])
        items.append(
            {
                "seed_key": entry["seed_key"],
                "skill": "listening",
                "subtype": entry["subtype"],
                "payload": payload,
            }
        )
    return items
