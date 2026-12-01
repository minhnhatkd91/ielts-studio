"""3 full 4-skill IELTS Diagnostic Placement Tests (2 Academic + 1 General Training)."""

from __future__ import annotations

from typing import Any

_TFNG = ["TRUE", "FALSE", "NOT GIVEN"]

_PLACEMENTS: list[dict[str, Any]] = [
    {
        "seed_key": "p-01",
        "subtype": "Academic",
        "payload": {
            "listening": {
                "title": "Finding Student Accommodation",
                "context_vi": "Sinh viên gọi đến văn phòng nhà ở để hỏi thuê phòng học kỳ mới.",
                "dialogue": [
                    {"speaker": "Officer", "text": "Good afternoon, Student Accommodation Office. How can I help?"},
                    {"speaker": "Student", "text": "Hi, I'm looking for a room close to campus for next semester."},
                    {"speaker": "Officer", "text": "We have Oak Hall, a ten-minute walk away, and Riverside House, which is cheaper but requires a bus."},
                    {"speaker": "Student", "text": "How much is Oak Hall per week?"},
                    {"speaker": "Officer", "text": "One hundred and sixty-five pounds including bills. Riverside House is one hundred and thirty plus bills."},
                    {"speaker": "Student", "text": "I prefer walking. Does Oak Hall have a kitchen?"},
                    {"speaker": "Officer", "text": "Each flat of six students shares one kitchen. Applications close on the thirtieth of June, though I recommend applying by the end of May."},
                ],
                "questions": [
                    {"id": "1", "question": "Which accommodation is closer to campus?", "options": ["A. Riverside House", "B. Oak Hall", "C. Same distance", "D. Neither"], "correct_answer": "B. Oak Hall", "explanation_vi": "Oak Hall đi bộ 10 phút; Riverside phải đi buýt."},
                    {"id": "2", "question": "Weekly cost of Oak Hall?", "options": ["A. £130", "B. £150", "C. £165", "D. £180"], "correct_answer": "C. £165", "explanation_vi": "£130 là giá Riverside House (bẫy)."},
                    {"id": "3", "question": "How many students share a kitchen?", "options": ["A. Four", "B. Five", "C. Six", "D. Eight"], "correct_answer": "C. Six", "explanation_vi": "'Each flat of six students shares one kitchen'."},
                    {"id": "4", "question": "Official application deadline?", "options": ["A. End of May", "B. 30th May", "C. 30th June", "D. 1st July"], "correct_answer": "C. 30th June", "explanation_vi": "Cuối tháng 5 chỉ là lời khuyên nộp sớm; hạn chính thức là 30/6."},
                ],
            },
            "reading": {
                "title": "The Benefits of Learning a Second Language",
                "passage": (
                    "Learning a second language is often promoted for practical reasons such as better job prospects. However, researchers also study its effects on the brain. "
                    "Brain imaging shows bilingual people tend to have more grey matter in areas linked to attention and memory. Switching between two languages acts like mental exercise.\n\n"
                    "A study in Canada found that bilingual patients developed symptoms of dementia around four years later, on average, than monolingual patients. "
                    "Bilingualism does not prevent the disease, but helps the brain cope with damage for longer. Most experts agree it is never too late for adults to start and enjoy cultural rewards."
                ),
                "questions": [
                    {"id": "1", "qtype": "True/False/Not Given", "question": "Bilingual people may have more grey matter in areas linked to memory.", "options": _TFNG, "correct_answer": "TRUE", "explanation_vi": "Khớp đoạn 1."},
                    {"id": "2", "qtype": "True/False/Not Given", "question": "Speaking two languages completely prevents dementia.", "options": _TFNG, "correct_answer": "FALSE", "explanation_vi": "Bài nói rõ 'does not prevent the disease'."},
                    {"id": "3", "qtype": "Multiple Choice", "question": "In the Canadian study, bilingual patients developed symptoms...", "options": ["A. at the same age", "B. about four years later", "C. ten years later", "D. only after 90"], "correct_answer": "B. about four years later", "explanation_vi": "Muộn hơn trung bình 4 năm."},
                    {"id": "4", "qtype": "Multiple Choice", "question": "What do most experts agree on?", "options": ["A. Only children can learn", "B. Adults can still benefit from learning a language", "C. Everyone sounds native", "D. Grammar is useless"], "correct_answer": "B. Adults can still benefit from learning a language", "explanation_vi": "'never too late for adults to start'."},
                ],
            },
            "writing": {
                "prompt": "Some people think that young people should do unpaid community work in their free time. Do you agree or disagree? Write 80–130 words with clear reasons and an example.",
                "guidance_vi": "Nêu rõ quan điểm ngay câu đầu, đưa 1–2 lý do + 1 ví dụ cụ thể và câu kết ngắn gọn.",
                "min_words": 90,
            },
            "speaking": {
                "topic": "Free time and hobbies",
                "questions": [
                    "What do you usually do in your free time?",
                    "Is there a hobby you would like to try in the future? Why?",
                    "Do you think people today have less free time than in the past?",
                ],
                "guidance_vi": "Trả lời mỗi câu 2–3 câu tự nhiên, không cần từ vựng quá khó.",
            },
        },
    },
    {
        "seed_key": "p-02",
        "subtype": "Academic",
        "payload": {
            "listening": {
                "title": "Booking a Guided City Walking Tour",
                "context_vi": "Du khách gọi điện đặt tour đi bộ tham quan khu phố cổ.",
                "dialogue": [
                    {"speaker": "Guide", "text": "Old Quarter Walking Tours, good morning!"},
                    {"speaker": "Visitor", "text": "Hi, I'd like to book two tickets for tomorrow's morning tour."},
                    {"speaker": "Guide", "text": "Certainly. The tour lasts ninety minutes and starts at ten a.m. outside the clock tower—not the train station, where our afternoon tour starts."},
                    {"speaker": "Visitor", "text": "How much are the tickets?"},
                    {"speaker": "Guide", "text": "Adults are fifteen pounds each, and students with ID pay ten pounds."},
                    {"speaker": "Visitor", "text": "We're both adults, so thirty pounds total. Is lunch included?"},
                    {"speaker": "Guide", "text": "Lunch isn't included, though we stop for a free cup of traditional coffee halfway through. Please wear comfortable shoes."},
                ],
                "questions": [
                    {"id": "1", "question": "How long does the walking tour last?", "options": ["A. 60 minutes", "B. 90 minutes", "C. 2 hours", "D. 3 hours"], "correct_answer": "B. 90 minutes", "explanation_vi": "90 phút."},
                    {"id": "2", "question": "Where does the morning tour start?", "options": ["A. Train station", "B. Outside the clock tower", "C. Museum", "D. Hotel"], "correct_answer": "B. Outside the clock tower", "explanation_vi": "Bẫy: nhà ga là điểm xuất phát tour buổi chiều."},
                    {"id": "3", "question": "Total price the visitor will pay?", "options": ["A. £15", "B. £20", "C. £25", "D. £30"], "correct_answer": "D. £30", "explanation_vi": "2 vé người lớn × £15 = £30."},
                    {"id": "4", "question": "What is included for free during the tour?", "options": ["A. Lunch", "B. Traditional coffee", "C. A guidebook", "D. Bus ticket"], "correct_answer": "B. Traditional coffee", "explanation_vi": "Không bao gồm bữa trưa nhưng có 1 ly cà phê miễn phí."},
                ],
            },
            "reading": {
                "title": "Why Short Breaks Improve Focus",
                "passage": (
                    "Many workers believe that staying at their desk for hours without stopping is the fastest way to finish a project. However, cognitive studies show that human attention naturally drops after about 50 minutes of intense focus.\n\n"
                    "Taking a five-minute break—such as standing up, stretching or looking out of a window—allows the brain to reset. Interestingly, scrolling through social media during a break does not refresh the mind as effectively because reading posts still demands mental processing. Short physical breaks consistently lead to fewer mistakes and steadier energy."
                ),
                "questions": [
                    {"id": "1", "qtype": "True/False/Not Given", "question": "Human attention tends to fall after roughly 50 minutes of intense work.", "options": _TFNG, "correct_answer": "TRUE", "explanation_vi": "Khớp đoạn 1."},
                    {"id": "2", "qtype": "True/False/Not Given", "question": "Checking social media is the best way to refresh the brain during a break.", "options": _TFNG, "correct_answer": "FALSE", "explanation_vi": "Lướt mạng xã hội vẫn bắt não xử lý nên không giúp nghỉ hiệu quả → FALSE."},
                    {"id": "3", "qtype": "Multiple Choice", "question": "Which break activity helps the brain reset best?", "options": ["A. Answering emails", "B. Stretching or looking out a window", "C. Reading news online", "D. Working faster"], "correct_answer": "B. Stretching or looking out a window", "explanation_vi": "Đứng dậy giãn cơ hoặc nhìn ra cửa sổ."},
                    {"id": "4", "qtype": "Multiple Choice", "question": "What is one benefit of short physical breaks?", "options": ["A. Higher pay", "B. Fewer mistakes", "C. Shorter working hours", "D. Faster typing"], "correct_answer": "B. Fewer mistakes", "explanation_vi": "Ít sai sót và năng lượng ổn định hơn."},
                ],
            },
            "writing": {
                "prompt": "More people today choose to work from home instead of going to an office. Do you think this is a positive or negative development? Write 80–130 words.",
                "guidance_vi": "Nêu rõ quan điểm tích cực/tiêu cực (hoặc cả hai mặt), đưa 2 ý ngắn gọn kèm ví dụ.",
                "min_words": 90,
            },
            "speaking": {
                "topic": "Daily routine and technology",
                "questions": [
                    "What is a typical weekday like for you?",
                    "Which app or website do you use most often every day?",
                    "Do you think people rely too much on smartphones nowadays?",
                ],
                "guidance_vi": "Trả lời tự nhiên từng câu, nhớ chia thì hiện tại đơn cho thói quen hằng ngày.",
            },
        },
    },
    {
        "seed_key": "p-03",
        "subtype": "General Training",
        "payload": {
            "listening": {
                "title": "Enquiring About a Part-Time Job at a Café",
                "context_vi": "Ứng viên gọi điện hỏi thông tin việc làm bán thời gian tại quán cà phê.",
                "dialogue": [
                    {"speaker": "Manager", "text": "Sunrise Café, Hannah speaking."},
                    {"speaker": "Alex", "text": "Hi Hannah, I saw your poster looking for a weekend barista."},
                    {"speaker": "Manager", "text": "Yes! We need someone for Saturdays and Sundays, from seven thirty a.m. to two thirty p.m. Pay is twelve pounds per hour plus free lunch."},
                    {"speaker": "Alex", "text": "Do I need previous coffee-making experience?"},
                    {"speaker": "Manager", "text": "Experience is helpful, but full paid training is provided in your first week. Can you come for a short interview this Wednesday at three p.m.?"},
                    {"speaker": "Alex", "text": "Wednesday at three works perfectly. Should I bring my CV?"},
                    {"speaker": "Manager", "text": "Yes, please bring a printed copy of your CV and ask for Hannah at the counter."},
                ],
                "questions": [
                    {"id": "1", "question": "Which days is the job for?", "options": ["A. Weekdays", "B. Saturdays and Sundays", "C. Mondays only", "D. Every day"], "correct_answer": "B. Saturdays and Sundays", "explanation_vi": "Thứ Bảy và Chủ nhật."},
                    {"id": "2", "question": "Hourly pay rate?", "options": ["A. £10", "B. £11", "C. £12", "D. £15"], "correct_answer": "C. £12", "explanation_vi": "£12 mỗi giờ kèm bữa trưa miễn phí."},
                    {"id": "3", "question": "Is previous experience strictly required?", "options": ["A. Yes, 2 years", "B. No, paid training is provided", "C. Only for managers", "D. Not mentioned"], "correct_answer": "B. No, paid training is provided", "explanation_vi": "Được đào tạo có lương tuần đầu."},
                    {"id": "4", "question": "When is the interview?", "options": ["A. Tuesday 3 p.m.", "B. Wednesday 3 p.m.", "C. Friday 2 p.m.", "D. Saturday morning"], "correct_answer": "B. Wednesday 3 p.m.", "explanation_vi": "3 giờ chiều thứ Tư."},
                ],
            },
            "reading": {
                "title": "Community Centre — Evening Classes Notice",
                "passage": (
                    "Oakwood Community Centre offers affordable evening classes for local adults every term. Courses run for eight weeks on Monday, Tuesday or Thursday evenings from 7:00 p.m. to 9:00 p.m.\n\n"
                    "Fees are £64 per course, payable at least one week before classes start. Seniors over 65 and full-time students pay half price (£32). If a course does not reach a minimum of six enrolments, it will be cancelled and all fees refunded in full."
                ),
                "questions": [
                    {"id": "1", "qtype": "True/False/Not Given", "question": "Evening classes are held on Wednesday nights.", "options": _TFNG, "correct_answer": "FALSE", "explanation_vi": "Chỉ học thứ 2, thứ 3 và thứ 5 → FALSE."},
                    {"id": "2", "qtype": "True/False/Not Given", "question": "Full-time students pay £32 per course.", "options": _TFNG, "correct_answer": "TRUE", "explanation_vi": "Giảm một nửa còn £32 → TRUE."},
                    {"id": "3", "qtype": "Multiple Choice", "question": "How long does each course last?", "options": ["A. 4 weeks", "B. 6 weeks", "C. 8 weeks", "D. 12 weeks"], "correct_answer": "C. 8 weeks", "explanation_vi": "8 tuần."},
                    {"id": "4", "qtype": "Multiple Choice", "question": "What happens if fewer than six people enrol?", "options": ["A. Price increases", "B. The course is cancelled with full refund", "C. Class moves online", "D. Only 4 weeks are taught"], "correct_answer": "B. The course is cancelled with full refund", "explanation_vi": "Hủy lớp và hoàn 100% học phí."},
                ],
            },
            "writing": {
                "prompt": "Write a short email (80–120 words) to a friend inviting them to spend a weekend in your hometown. Say when to come and two activities you can do together.",
                "guidance_vi": "Dùng giọng văn thân mật (Dear..., Best wishes), đủ 2 ý: thời gian và 2 hoạt động sẽ làm cùng nhau.",
                "min_words": 80,
            },
            "speaking": {
                "topic": "Hometown and travel",
                "questions": [
                    "Where do you live now, and do you like it?",
                    "What is a good place for tourists to visit in your country?",
                    "Do you prefer travelling alone or with family and friends?",
                ],
                "guidance_vi": "Trả lời ngắn gọn, rõ ràng, mỗi câu thêm 1 lý do với 'because'.",
            },
        },
    },
]


def build_placement_items() -> list[dict[str, Any]]:
    return [
        {
            "seed_key": entry["seed_key"],
            "skill": "placement",
            "subtype": entry["subtype"],
            "payload": entry["payload"],
        }
        for entry in _PLACEMENTS
    ]
