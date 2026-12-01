"""4 Full-length IELTS Listening Parts (Level 3 · 10 Questions per Part: Part 1, Part 2, Part 3, Part 4)."""

from __future__ import annotations

from typing import Any

from app.bank_data import vocab as _v


EXTENDED_LISTENINGS: list[dict[str, Any]] = [
    # ==================== FULL PART 1 (10 Questions — Everyday Form Completion + Distractors) ====================
    {
        "seed_key": "l-l3-01",
        "subtype": "Part 1",
        "payload": {
            "level": "Level 3",
            "level_label": "Level 3 · Chuẩn thi (10 câu · Part 1)",
            "title": "Full Part 1: Registering for a Community Cycling Event",
            "part": "Part 1",
            "context_vi": "Một người dân gọi đến ban tổ chức sự kiện đạp xe cộng đồng cuối tuần để đăng ký tham gia (10 câu chuẩn đề thi Part 1 với bẫy tự sửa lời, đánh vần và số liệu).",
            "dialogue": [
                {"speaker": "Organiser", "text": "Good afternoon, Greenwheel Community Cycling Events. Hannah speaking. How can I help?"},
                {"speaker": "Mark", "text": "Hi Hannah, I'd like to sign up for the charity bike ride next month."},
                {"speaker": "Organiser", "text": "Wonderful! Let me take your details on our registration form. First, could I have your full name?"},
                {"speaker": "Mark", "text": "Yes, it's Mark Henderson. Oh, wait—people often spell it wrong, so the surname is H-E-N-D-E-R-S-O-N."},
                {"speaker": "Organiser", "text": "Got it, Henderson. And what's the best phone number to text you race-day updates?"},
                {"speaker": "Mark", "text": "It's oh seven eight, double four, six two nine, three one."},
                {"speaker": "Organiser", "text": "Lovely. Now, we offer three route distances: the twenty-kilometre family loop, the forty-five-kilometre coastal trail, and the eighty-kilometre hill challenge. Which one would you like?"},
                {"speaker": "Mark", "text": "I originally thought about the eighty-kilometre one, but I hurt my knee last month, so I'd better stick to the forty-five-kilometre coastal trail instead."},
                {"speaker": "Organiser", "text": "Smart choice! That route starts at eight fifteen in the morning, though we ask riders to arrive by seven forty-five to pick up their number badge."},
                {"speaker": "Mark", "text": "Seven forty-five—no problem. Where exactly is the starting point? Is it still outside the Town Hall?"},
                {"speaker": "Organiser", "text": "It was at the Town Hall last year, but because of roadworks we've moved the start line to the West Park Gate."},
                {"speaker": "Mark", "text": "Okay, West Park Gate. How much is the entry fee?"},
                {"speaker": "Organiser", "text": "If you register today before the fifteenth of May, it's twenty-eight pounds. After that date it goes up to thirty-five pounds."},
                {"speaker": "Mark", "text": "Today is the twelfth, so twenty-eight pounds! Does that include a cycling jersey?"},
                {"speaker": "Organiser", "text": "The jersey costs extra, I'm afraid, but the entry fee includes a free water bottle, snacks at two rest stops, and a hot lunch at the finish line."},
                {"speaker": "Mark", "text": "Sounds great. Speaking of lunch, I'm a vegetarian—do I need to note that now?"},
                {"speaker": "Organiser", "text": "Yes, I'll tick the vegetarian meal box for you. Also, will you bring your own bike or do you need to hire one?"},
                {"speaker": "Mark", "text": "I have my own road bike, though I do need to hire a helmet because mine cracked yesterday."},
                {"speaker": "Organiser", "text": "No worries, helmet hire is just five pounds, paid on the morning. Lastly, could you give me an emergency contact name and relationship?"},
                {"speaker": "Mark", "text": "Sure, put down my sister, Claire—that's C-L-A-I-R-E."},
                {"speaker": "Organiser", "text": "All done, Mark! You'll get your confirmation email within an hour. See you on Sunday the twenty-fourth of May!"},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "Applicant's surname: Mark ______", "options": [], "correct_answer": "Henderson", "paraphrase_note_vi": "Đánh vần H-E-N-D-E-R-S-O-N."},
                {"id": "2", "qtype": "Gap-fill", "question": "Mobile phone number: 078 ______ 62931 (TWO DIGITS)", "options": [], "correct_answer": "44", "paraphrase_note_vi": "Nghe 'double four' = 44."},
                {"id": "3", "qtype": "Gap-fill", "question": "Chosen route distance: ______ kilometres", "options": [], "correct_answer": "45 / forty-five", "paraphrase_note_vi": "Bẫy: ban đầu định chọn 80 km nhưng đau đầu gối → chốt 45 km."},
                {"id": "4", "qtype": "Gap-fill", "question": "Recommended arrival time to collect badge: ______ a.m.", "options": [], "correct_answer": "7:45 / 7.45 / seven forty-five", "paraphrase_note_vi": "Bẫy: 8:15 là giờ xuất phát; giờ cần có mặt là 7:45."},
                {"id": "5", "qtype": "Gap-fill", "question": "This year's starting location: ______ Park Gate (ONE WORD)", "options": [], "correct_answer": "West", "paraphrase_note_vi": "Bẫy: Town Hall là địa điểm năm ngoái; năm nay dời sang West Park Gate."},
                {"id": "6", "qtype": "Gap-fill", "question": "Entry fee Mark will pay today: £______", "options": [], "correct_answer": "28 / twenty-eight", "paraphrase_note_vi": "Đăng ký trước 15/5 giá £28 (£35 là bẫy đăng ký muộn)."},
                {"id": "7", "qtype": "Multiple Choice", "question": "Which item is NOT included in the standard entry fee?", "options": ["A. A water bottle", "B. A cycling jersey", "C. Snacks at rest stops", "D. A hot lunch"], "correct_answer": "B. A cycling jersey", "paraphrase_note_vi": "Áo đạp xe ('jersey') phải trả thêm tiền ('costs extra')."},
                {"id": "8", "qtype": "Gap-fill", "question": "Special lunch requirement: ______", "options": [], "correct_answer": "vegetarian", "paraphrase_note_vi": "Mark ăn chay ('vegetarian')."},
                {"id": "9", "qtype": "Gap-fill", "question": "Equipment Mark needs to hire: a ______", "options": [], "correct_answer": "helmet", "paraphrase_note_vi": "Mark có xe riêng nhưng cần thuê mũ bảo hiểm ('helmet')."},
                {"id": "10", "qtype": "Gap-fill", "question": "Event date: Sunday ______ May", "options": [], "correct_answer": "24 / 24th / twenty-fourth", "paraphrase_note_vi": "Câu chốt cuối cùng: 'Sunday the twenty-fourth of May' (12/5 và 15/5 là bẫy)."},
            ],
            "key_vocab": [
                _v("roadworks", "/ˈrəʊd.wɜːks/", "công trình sửa đường", "Traffic slowed due to roadworks.", "5.5+"),
                _v("jersey", "/ˈdʒɜː.zi/", "áo thể thao / áo đạp xe", "Riders wore bright yellow jerseys.", "6.0+"),
                _v("cracked", "/krækt/", "bị nứt", "Replace a helmet if it is cracked.", "5.5+"),
                _v("confirmation", "/ˌkɒn.fəˈmeɪ.ʃən/", "xác nhận", "You will receive a confirmation email.", "5.5+"),
            ],
        },
    },

    # ==================== FULL PART 2 (10 Questions — Public Monologue & Facility Tour) ====================
    {
        "seed_key": "l-l3-02",
        "subtype": "Part 2",
        "payload": {
            "level": "Level 3",
            "level_label": "Level 3 · Chuẩn thi (10 câu · Part 2)",
            "title": "Full Part 2: Orientation Talk at Harborview Botanical Gardens",
            "part": "Part 2",
            "context_vi": "Hướng dẫn viên giới thiệu lịch sử, bản đồ khu vực, lịch tham quan và nội quy tại Vườn Bách thảo Harborview (độc thoại chuẩn Part 2 · 10 câu).",
            "dialogue": [
                {"speaker": "Guide", "text": "Welcome everyone to Harborview Botanical Gardens! My name is Elena, and before you set off to explore, I'd like to spend a few minutes telling you about the gardens and our special activities today."},
                {"speaker": "Guide", "text": "The gardens first opened to the public in eighteen ninety-two on land donated by a local shipbuilder. Back then, visitors came mostly to admire rare roses, whereas today we care for more than four thousand plant species from six continents."},
                {"speaker": "Guide", "text": "Let me give you a quick idea of the layout using the map in your brochure. Straight ahead from the Main Entrance is the Glass Conservatory, which houses our tropical rainforest collection. Please note that the roof walkway inside the conservatory is closed this week for glass cleaning, though the ground-floor paths remain open."},
                {"speaker": "Guide", "text": "If you turn left at the entrance fountain and follow the oak trees, you'll reach the Japanese Water Garden—our quietest spot for photography. On the opposite side, to the right of the fountain, sits the Heritage Café, which serves soups, salads and homemade scones using herbs grown right here in our kitchen plot."},
                {"speaker": "Guide", "text": "Further north past the conservatory lies the Medicinal Herb Terrace, and right next to it is our brand-new Children's Discovery Meadow, which opened just last April with wooden climbing bridges and a barefoot sensory trail."},
                {"speaker": "Guide", "text": "Now for today's free guided walks. Our morning walk focuses on native coastal birds and starts at eleven o'clock from the stone arch near the café. The afternoon walk at two thirty explores desert cacti and succulent plants, departing from the conservatory steps. Both walks last about forty-five minutes and require no advance booking."},
                {"speaker": "Guide", "text": "For visitors who prefer to move slowly or have limited mobility, our electric shuttle bus loops around the perimeter road every twenty minutes. Tickets cost three pounds for an all-day pass, and children under twelve ride free."},
                {"speaker": "Guide", "text": "Before we finish, just two polite reminders to help protect our collection. First, while you are welcome to picnic on the South Lawn, we ask that you do not feed the ducks by the pond, as bread harms their health. Second, dogs are permitted only in the outer Woodland Trail and must be kept on a short lead at all times—with the obvious exception of assistance dogs, which are welcome everywhere."},
                {"speaker": "Guide", "text": "Our gift shop by the exit stays open until five fifteen, fifteen minutes before the garden gates lock at five thirty. Have a wonderful day!"},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "The gardens originally opened to the public in ______.", "options": [], "correct_answer": "1892", "paraphrase_note_vi": "Nghe 'eighteen ninety-two'."},
                {"id": "2", "qtype": "Gap-fill", "question": "Today the gardens look after over ______ plant species. (A NUMBER)", "options": [], "correct_answer": "4,000 / 4000 / four thousand", "paraphrase_note_vi": "'more than four thousand plant species'."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Which part of the Glass Conservatory is currently closed?", "options": ["A. The ground-floor paths", "B. The main entrance", "C. The roof walkway", "D. The tropical pond"], "correct_answer": "C. The roof walkway", "paraphrase_note_vi": "Lối đi trên mái ('roof walkway') đóng cửa lau kính; tầng trệt vẫn mở."},
                {"id": "4", "qtype": "Multiple Choice", "question": "Where is the Heritage Café located relative to the entrance fountain?", "options": ["A. Straight ahead", "B. To the left", "C. To the right", "D. Behind the Woodland Trail"], "correct_answer": "C. To the right", "paraphrase_note_vi": "Bên trái là Vườn Nhật; bên phải đài phun nước ('to the right of the fountain') là quán Café."},
                {"id": "5", "qtype": "Gap-fill", "question": "The new Children's Discovery Meadow opened last ______.", "options": [], "correct_answer": "April", "paraphrase_note_vi": "'opened just last April'."},
                {"id": "6", "qtype": "Gap-fill", "question": "Topic of the 11:00 a.m. guided walk: native coastal ______.", "options": [], "correct_answer": "birds", "paraphrase_note_vi": "Bẫy: xương rồng ('desert cacti') là chuyến buổi chiều 2:30."},
                {"id": "7", "qtype": "Gap-fill", "question": "How long does each guided walk last? ______ minutes", "options": [], "correct_answer": "45 / forty-five", "paraphrase_note_vi": "'last about forty-five minutes'."},
                {"id": "8", "qtype": "Multiple Choice", "question": "How often does the electric shuttle bus run?", "options": ["A. Every 10 minutes", "B. Every 15 minutes", "C. Every 20 minutes", "D. Every 30 minutes"], "correct_answer": "C. Every 20 minutes", "paraphrase_note_vi": "'loops around the perimeter road every twenty minutes'."},
                {"id": "9", "qtype": "Gap-fill", "question": "Visitors are asked NOT to feed the ______ near the pond.", "options": [], "correct_answer": "ducks", "paraphrase_note_vi": "'do not feed the ducks by the pond'."},
                {"id": "10", "qtype": "Gap-fill", "question": "Garden gates lock at ______ p.m.", "options": [], "correct_answer": "5:30 / 5.30 / five thirty", "paraphrase_note_vi": "Bẫy: 5:15 là giờ đóng cửa hàng lưu niệm; cổng vườn khóa lúc 5:30."},
            ],
            "key_vocab": [
                _v("conservatory", "/kənˈsɜː.və.tər.i/", "nhà kính trồng cây", "Tropical plants thrive inside the conservatory.", "6.5+"),
                _v("perimeter", "/pəˈrɪm.ɪ.tər/", "chu vi, đường vòng ngoài", "The shuttle follows the perimeter road.", "6.5+"),
                _v("mobility", "/məʊˈbɪl.ə.ti/", "khả năng di chuyển", "Ramps help visitors with limited mobility.", "6.0+"),
                _v("brochure", "/ˈbrəʊ.ʃər/", "tờ gấp giới thiệu", "Check the map inside your brochure.", "5.5+"),
            ],
        },
    },

    # ==================== FULL PART 3 (10 Questions — Academic Student Discussion) ====================
    {
        "seed_key": "l-l3-03",
        "subtype": "Part 3",
        "payload": {
            "level": "Level 3",
            "level_label": "Level 3 · Chuẩn thi (10 câu · Part 3)",
            "title": "Full Part 3: Planning a University Research Project on Food Waste",
            "part": "Part 3",
            "context_vi": "Hai sinh viên (Sam & Priya) thảo luận với nhau để chốt kế hoạch làm đề tài khảo sát lãng phí thực phẩm tại căng tin đại học (chuẩn Part 3 · 10 câu).",
            "dialogue": [
                {"speaker": "Sam", "text": "Hi Priya! Thanks for meeting me in the library. We need to submit our research proposal on campus food waste by Friday afternoon, don't we?"},
                {"speaker": "Priya", "text": "Actually, Dr. Morales sent an email this morning pushing the deadline back to Monday at noon because the computer lab is closed tomorrow."},
                {"speaker": "Sam", "text": "Oh, what a relief! That gives us the weekend to polish it. First, should we focus on all three university cafeterias or just one?"},
                {"speaker": "Priya", "text": "I initially thought covering all three would look impressive, but realistically we only have two weeks to collect data. Focusing solely on the Main Dining Hall will give us much cleaner numbers."},
                {"speaker": "Sam", "text": "Agreed. How should we measure the waste? Asking students to fill out a questionnaire about how much food they throw away is quick, right?"},
                {"speaker": "Priya", "text": "True, though people usually underestimate how much they waste on surveys because they feel embarrassed. What if we weigh the leftover food bins after lunch for five days AND run a short five-question survey to find out WHY they left food?"},
                {"speaker": "Sam", "text": "Combining weighing with a short survey is brilliant! Did you check the journal article Dr. Morales recommended—the 2021 study from Leeds University?"},
                {"speaker": "Priya", "text": "Yes! What surprised me most wasn't the total weight, it was that removing plastic trays cut plate waste by nearly twenty-five per cent. When students carry plates in their hands, they stop taking extra side dishes they can't finish."},
                {"speaker": "Sam", "text": "Wow, I expected smaller portion sizes to be the biggest factor, not removing trays! We should definitely cite that finding in our literature review."},
                {"speaker": "Priya", "text": "Now let's divide the practical jobs so we don't duplicate work. I've already spoken to the cafeteria manager—she's happy to let us weigh the bins as long as we wear gloves and stay out of the kitchen staff's way."},
                {"speaker": "Sam", "text": "Awesome. I'm pretty good with spreadsheets, so I can build the online survey form and analyse the statistics once we collect them."},
                {"speaker": "Priya", "text": "Deal! Then I'll write the ethics approval form and draft the literature review section. Should we include an interview with the head chef too?"},
                {"speaker": "Sam", "text": "Hmm, Dr. Morales warned that transcribing long interviews takes ages. Maybe just a ten-minute informal chat with the chef for background context, rather than a formal recorded interview."},
                {"speaker": "Priya", "text": "Good call. And for the final presentation in week ten, let's make sure we display our bin-weight results as clear bar charts instead of cramming giant tables onto the slides."},
                {"speaker": "Sam", "text": "Definitely—simple visuals always keep the audience awake!"},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "New deadline for the research proposal: ______ at noon", "options": [], "correct_answer": "Monday", "paraphrase_note_vi": "Bẫy: ban đầu là thứ Sáu ('Friday'), thầy Morales vừa dời sang thứ Hai ('Monday')."},
                {"id": "2", "qtype": "Multiple Choice", "question": "Why do the students decide to study only the Main Dining Hall?", "options": ["A. The other two cafeterias are closed", "B. They have limited time to gather accurate data", "C. Dr. Morales forbade them from visiting three halls", "D. The Main Dining Hall wastes the least food"], "correct_answer": "B. They have limited time to gather accurate data", "paraphrase_note_vi": "Chỉ có 2 tuần thu thập số liệu nên tập trung 1 căng tin cho chuẩn."},
                {"id": "3", "qtype": "Multiple Choice", "question": "What weakness of questionnaires does Priya point out?", "options": ["A. Students refuse to read them", "B. People tend to under-report how much food they waste", "C. They cost too much to print", "D. The questions take an hour to answer"], "correct_answer": "B. People tend to under-report how much food they waste", "paraphrase_note_vi": "'underestimate' = under-report (khai ít hơn thực tế vì ngại)."},
                {"id": "4", "qtype": "Gap-fill", "question": "They will weigh the leftover food bins for ______ days.", "options": [], "correct_answer": "5 / five", "paraphrase_note_vi": "'for five days'."},
                {"id": "5", "qtype": "Gap-fill", "question": "In the Leeds University study, removing plastic ______ cut waste by nearly 25%.", "options": [], "correct_answer": "trays", "paraphrase_note_vi": "Bỏ khay nhựa ('removing plastic trays') khiến sinh viên bớt lấy thừa món phụ."},
                {"id": "6", "qtype": "Multiple Choice", "question": "What had Sam originally expected to be the biggest cause of waste reduction?", "options": ["A. Higher food prices", "B. Removing trays", "C. Smaller portion sizes", "D. Better vegetarian dishes"], "correct_answer": "C. Smaller portion sizes", "paraphrase_note_vi": "Sam nói: 'I expected smaller portion sizes to be the biggest factor'."},
                {"id": "7", "qtype": "Gap-fill", "question": "Condition set by the cafeteria manager: students must wear ______ when weighing bins.", "options": [], "correct_answer": "gloves", "paraphrase_note_vi": "'as long as we wear gloves'."},
                {"id": "8", "qtype": "Multiple Choice", "question": "Which task will Sam take responsibility for?", "options": ["A. Writing the ethics approval form", "B. Drafting the literature review", "C. Creating the survey and analysing the statistics", "D. Talking to the cafeteria manager"], "correct_answer": "C. Creating the survey and analysing the statistics", "paraphrase_note_vi": "Sam giỏi spreadsheet → làm khảo sát online & phân tích số liệu; Priya làm ethics & literature review."},
                {"id": "9", "qtype": "Multiple Choice", "question": "Why do they decide against a formal recorded interview with the head chef?", "options": ["A. The chef is on holiday", "B. Transcribing long interviews is very time-consuming", "C. They do not have a microphone", "D. The chef dislikes students"], "correct_answer": "B. Transcribing long interviews is very time-consuming", "paraphrase_note_vi": "'takes ages' = very time-consuming."},
                {"id": "10", "qtype": "Gap-fill", "question": "For the final presentation, they will show results using clear ______ charts.", "options": [], "correct_answer": "bar", "paraphrase_note_vi": "'clear bar charts' thay vì bảng khổng lồ."},
            ],
            "key_vocab": [
                _v("underestimate", "/ˌʌn.dəˈres.tɪ.meɪt/", "đánh giá thấp / khai ít hơn thực tế", "People often underestimate their sugar intake.", "6.0+"),
                _v("portion", "/ˈpɔː.ʃən/", "khẩu phần ăn", "Smaller portions reduce food waste.", "5.5+"),
                _v("literature review", "/ˈlɪt.rə.tʃər rɪˈvjuː/", "tổng quan tài liệu nghiên cứu", "She drafted the literature review first.", "6.5+"),
                _v("transcribe", "/trænˈskraɪb/", "gõ chép lại băng ghi âm", "Transcribing interviews takes several hours.", "6.5+"),
            ],
        },
    },

    # ==================== FULL PART 4 (10 Questions — Academic Lecture Note Completion) ====================
    {
        "seed_key": "l-l3-04",
        "subtype": "Part 4",
        "payload": {
            "level": "Level 3",
            "level_label": "Level 3 · Chuẩn thi (10 câu · Part 4)",
            "title": "Full Part 4: Biomimicry — Designing Technology Inspired by Nature",
            "part": "Part 4",
            "context_vi": "Bài giảng học thuật đại học về Phỏng sinh học (Biomimicry) — cách kỹ sư học hỏi tự nhiên để thiết kế tàu cao tốc, vật liệu dính và tòa nhà xanh (chuẩn Part 4 · 10 câu).",
            "dialogue": [
                {"speaker": "Lecturer", "text": "Good morning everyone. Today's engineering lecture looks at biomimicry—the practice of solving human design problems by imitating strategies that nature has refined over billions of years."},
                {"speaker": "Lecturer", "text": "Perhaps the earliest famous modern example happened in nineteen forty-one, when a Swiss engineer named George de Mestral returned from a walk in the Alps with his dog. Curious about why tiny plant seeds stuck so stubbornly to his trousers and his dog's fur, he examined them under a microscope and discovered hundreds of microscopic hooks. Eight years of experiments later, he patented the hook-and-loop fastener we now call Velcro."},
                {"speaker": "Lecturer", "text": "Let's move on to transport engineering—specifically Japan's famous Shinkansen bullet train. In the early nineteen nineties, engineers faced an unexpected acoustic problem: whenever a train travelling at three hundred kilometres per hour shot out of a narrow tunnel, it pushed a wave of compressed air ahead of it, producing a thunderous sonic boom that disturbed residents living up to four hundred metres away."},
                {"speaker": "Lecturer", "text": "The chief design engineer, Eiji Nakatsu, happened to be a keen birdwatcher. He remembered how a kingfisher bird dives into water at high speed to catch fish while creating almost no splash, thanks to its long, narrow beak. Nakatsu redesigned the front nose of the bullet train to mirror the kingfisher's beak. The result was extraordinary: not only did tunnel noise fall well below legal limits, but the train also used fifteen per cent less electricity and travelled ten per cent faster."},
                {"speaker": "Lecturer", "text": "Biomimicry has also reshaped architecture. Consider the Eastgate Centre, an office and shopping complex built in Harare, Zimbabwe. Instead of relying on expensive conventional air conditioning in a hot climate, architect Mick Pearce studied African termite mounds. Although outdoor temperatures swing sharply between day and night, termites maintain a steady indoor nest temperature by opening and closing tiny air vents. Copying this passive ventilation system allowed the Eastgate Centre to use roughly ninety per cent less cooling energy than similar-sized buildings nearby."},
                {"speaker": "Lecturer", "text": "More recently, marine biologists and materials scientists have looked closely at shark skin. Rather than being smooth, a shark's skin is covered in tiny tooth-like ridges that reduce water drag and stop barnacles or bacteria from attaching. Hospitals are now testing plastic wall films patterned after shark skin to slow the spread of harmful bacteria on door handles and bed rails—without relying on harsh chemical disinfectants."},
                {"speaker": "Lecturer", "text": "Before we wrap up, a brief note of caution. Biomimicry is not simply copying the outward shape of an animal or leaf; true biomimicry requires understanding the underlying function and testing whether it still works at a human industrial scale. Next week, we'll look at how lotus leaves inspired self-cleaning glass."},
            ],
            "questions": [
                {"id": "1", "qtype": "Gap-fill", "question": "In 1941, Swiss engineer George de Mestral noticed plant seeds sticking to his trousers and his dog's ______.", "options": [], "correct_answer": "fur", "paraphrase_note_vi": "Nghe 'his dog's fur'."},
                {"id": "2", "qtype": "Gap-fill", "question": "Under a microscope, the seeds were covered in tiny ______, inspiring Velcro.", "options": [], "correct_answer": "hooks", "paraphrase_note_vi": "'hundreds of microscopic hooks'."},
                {"id": "3", "qtype": "Gap-fill", "question": "In the early 1990s, bullet trains exiting tunnels caused loud noise for residents up to ______ metres away.", "options": [], "correct_answer": "400 / four hundred", "paraphrase_note_vi": "Bẫy: 300 là tốc độ km/h; khoảng cách gây ồn là 400 mét."},
                {"id": "4", "qtype": "Gap-fill", "question": "Engineer Eiji Nakatsu copied the long, narrow ______ of a kingfisher bird.", "options": [], "correct_answer": "beak", "paraphrase_note_vi": "Mỏ chim bói cá ('beak')."},
                {"id": "5", "qtype": "Gap-fill", "question": "The redesigned bullet train used ______ per cent less electricity. (A NUMBER)", "options": [], "correct_answer": "15 / fifteen", "paraphrase_note_vi": "Bẫy: 10% là tốc độ tăng thêm; tiết kiệm điện là 15%."},
                {"id": "6", "qtype": "Gap-fill", "question": "The Eastgate Centre in Zimbabwe was inspired by African ______ mounds.", "options": [], "correct_answer": "termite", "paraphrase_note_vi": "Gò mối châu Phi ('termite mounds')."},
                {"id": "7", "qtype": "Gap-fill", "question": "The building uses around ______ per cent less energy for cooling than nearby buildings. (A NUMBER)", "options": [], "correct_answer": "90 / ninety", "paraphrase_note_vi": "'roughly ninety per cent less cooling energy'."},
                {"id": "8", "qtype": "Multiple Choice", "question": "Why are hospitals testing surfaces patterned after shark skin?", "options": ["A. They make walls look smoother", "B. They slow down bacteria without harsh chemicals", "C. They lower hospital room temperatures", "D. They reduce corridor noise"], "correct_answer": "B. They slow down bacteria without harsh chemicals", "paraphrase_note_vi": "Các gờ siêu nhỏ ngăn vi khuẩn bám vào tay nắm cửa & thành giường mà không cần hóa chất mạnh."},
                {"id": "9", "qtype": "Multiple Choice", "question": "What warning does the lecturer give at the end?", "options": ["A. Biomimicry works only for buildings", "B. Engineers must test the underlying function, not just copy an animal's shape", "C. Natural materials are too expensive", "D. Patents expire too quickly"], "correct_answer": "B. Engineers must test the underlying function, not just copy an animal's shape", "paraphrase_note_vi": "Không chỉ chép hình dáng bề ngoài mà phải hiểu cơ chế & thử nghiệm ở quy mô công nghiệp."},
                {"id": "10", "qtype": "Gap-fill", "question": "Next week's lecture will examine how lotus leaves inspired self-cleaning ______.", "options": [], "correct_answer": "glass", "paraphrase_note_vi": "Câu chốt cuối bài: 'self-cleaning glass'."},
            ],
            "key_vocab": [
                _v("imitate", "/ˈɪm.ɪ.teɪt/", "bắt chước, mô phỏng", "Engineers imitate efficient natural designs.", "6.0+"),
                _v("compressed", "/kəmˈprest/", "bị nén lại", "A wave of compressed air caused a boom.", "6.5+"),
                _v("ventilation", "/ˌven.tɪˈleɪ.ʃən/", "sự thông gió", "Passive ventilation reduces cooling costs.", "6.5+"),
                _v("disinfectant", "/ˌdɪs.ɪnˈfek.tənt/", "chất khử trùng", "Hospitals use strong disinfectants on floors.", "6.5+"),
            ],
        },
    },
]
