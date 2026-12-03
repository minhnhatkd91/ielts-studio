"""High-frequency verb phrases with a personal and an academic example."""
from .vocab_topics_part1 import make_card

PHRASES = [
    ("make progress","meɪk ˈprəʊɡres","tiến bộ","improve","progress (n/v)","I make progress when I practise daily.","Tôi tiến bộ khi luyện hằng ngày.","Regular feedback helps learners make progress.","Phản hồi thường xuyên giúp người học tiến bộ."),
    ("meet a deadline","miːt ə ˈdedlaɪn","hoàn thành đúng hạn","finish on time","deadline (n)","I use a calendar to meet a deadline.","Tôi dùng lịch để hoàn thành đúng hạn.","A clear plan helps teams meet a deadline.","Kế hoạch rõ ràng giúp nhóm kịp hạn."),
    ("gain experience","ɡeɪn ɪkˈspɪəriəns","tích lũy kinh nghiệm","build practical skills","experience (n/v)","I volunteer to gain experience.","Tôi tình nguyện để tích lũy kinh nghiệm.","Internships allow students to gain experience.","Thực tập giúp sinh viên tích lũy kinh nghiệm."),
    ("take responsibility","teɪk rɪˌspɒnsəˈbɪləti","chịu trách nhiệm","accept responsibility","responsible (adj)","I take responsibility for my mistakes.","Tôi chịu trách nhiệm về lỗi của mình.","Firms should take responsibility for waste.","Doanh nghiệp nên chịu trách nhiệm về rác thải."),
    ("raise awareness","reɪz əˈweənəs","nâng cao nhận thức","increase public understanding","aware (adj)","We raise awareness of road safety.","Chúng tôi nâng cao nhận thức về an toàn đường bộ.","Campaigns can raise awareness of health risks.","Chiến dịch có thể nâng cao nhận thức về rủi ro sức khỏe."),
    ("reduce congestion","rɪˈdjuːs kənˈdʒestʃən","giảm ùn tắc","ease traffic jams","congested (adj)","We share cars to reduce congestion.","Chúng tôi đi chung xe để giảm ùn tắc.","Better rail links may reduce congestion.","Đường sắt thuận tiện hơn có thể giảm ùn tắc."),
    ("cut emissions","kʌt ɪˈmɪʃənz","cắt giảm khí thải","reduce emissions","emit (v)","I cycle to cut emissions.","Tôi đạp xe để giảm khí thải.","Cleaner fuels can cut emissions.","Nhiên liệu sạch hơn có thể giảm khí thải."),
    ("conserve energy","kənˈsɜːv ˈenədʒi","tiết kiệm năng lượng","save energy","conservation (n)","We switch off lights to conserve energy.","Chúng tôi tắt đèn để tiết kiệm năng lượng.","Insulation helps households conserve energy.","Cách nhiệt giúp hộ gia đình tiết kiệm năng lượng."),
    ("protect wildlife","prəˈtekt ˈwaɪldlaɪf","bảo vệ động vật hoang dã","safeguard wild animals","protection (n)","I support groups that protect wildlife.","Tôi ủng hộ các nhóm bảo vệ động vật hoang dã.","Nature reserves help protect wildlife.","Khu bảo tồn giúp bảo vệ động vật hoang dã."),
    ("pose a threat","pəʊz ə θret","gây nguy cơ","present a danger","threaten (v)","Floods pose a threat to my village.","Lũ đe dọa làng tôi.","Rising temperatures pose a threat to crops.","Nhiệt độ tăng đe dọa mùa màng."),
    ("ease pressure","iːz ˈpreʃə","giảm áp lực","relieve strain","pressure (n/v)","Short breaks ease pressure at work.","Nghỉ ngắn giúp giảm áp lực công việc.","Local clinics can ease pressure on hospitals.","Phòng khám địa phương có thể giảm áp lực cho bệnh viện."),
    ("seek advice","siːk ədˈvaɪs","xin lời khuyên","ask for guidance","advise (v)","I seek advice from my tutor.","Tôi xin lời khuyên từ gia sư.","Patients should seek advice from a doctor.","Bệnh nhân nên hỏi ý kiến bác sĩ."),
    ("stay active","steɪ ˈæktɪv","duy trì vận động","keep moving","activity (n)","I swim to stay active.","Tôi bơi để duy trì vận động.","Safe parks help older adults stay active.","Công viên an toàn giúp người cao tuổi duy trì vận động."),
    ("build confidence","bɪld ˈkɒnfɪdəns","xây dựng sự tự tin","become more confident","confident (adj)","I rehearse to build confidence.","Tôi tập trước để tự tin hơn.","Small tasks can build confidence in beginners.","Nhiệm vụ nhỏ có thể giúp người mới tự tin."),
    ("broaden horizons","ˈbrɔːdən həˈraɪzənz","mở mang tầm nhìn","expand perspectives","broad (adj)","I think books broaden horizons.","Tôi nghĩ sách mở mang tầm nhìn.","Exchange programmes can broaden horizons.","Chương trình trao đổi có thể mở mang tầm nhìn."),
    ("bridge the gap","brɪdʒ ðə ɡæp","thu hẹp khoảng cách","narrow the divide","bridge (n/v)","My course helps bridge the gap between theory and practice.","Khóa học giúp tôi gắn lý thuyết với thực hành.","Grants can bridge the gap between rich and poor districts.","Trợ cấp có thể thu hẹp khoảng cách giữa vùng giàu và nghèo."),
    ("create jobs","kriˈeɪt dʒɒbz","tạo việc làm","generate employment","creation (n)","I hope the new shops create jobs.","Tôi hy vọng các cửa hàng mới tạo việc làm.","Investment in tourism can create jobs.","Đầu tư du lịch có thể tạo việc làm."),
    ("cover costs","ˈkʌvə kɒsts","trang trải chi phí","pay expenses","cost (n/v)","I work weekends to cover costs.","Tôi làm cuối tuần để trang trải chi phí.","Small fees help museums cover costs.","Phí nhỏ giúp bảo tàng trang trải chi phí."),
    ("draw a conclusion","drɔː ə kənˈkluːʒən","rút ra kết luận","reach a conclusion","conclude (v)","I need more facts to draw a conclusion.","Tôi cần thêm dữ kiện để kết luận.","The sample is too small to draw a conclusion.","Mẫu quá nhỏ để kết luận."),
    ("remain stable","rɪˈmeɪn ˈsteɪbəl","duy trì ổn định","stay steady","stability (n)","I hope rents remain stable.","Tôi hy vọng tiền thuê ổn định.","Demand may remain stable despite higher prices.","Nhu cầu có thể ổn định dù giá cao hơn.")
]


def collocation_topic():
    cards = []
    for number, (term, ipa, meaning, alternative, family, *examples) in enumerate(PHRASES, 1):
        cards.append(make_card(f"co-use-{number:02}", term, f"/{ipa}/", "CỤM ĐỘNG TỪ",
                               meaning, examples[0], [alternative], family, *examples))
    return dict(id="vt-verb-phrases", code="15", title="Cụm động từ thường dùng",
                subtitle="Speaking & Writing collocations", accent="mint",
                desc_vi="Học theo cặp câu giao tiếp và học thuật. Chú ý giới từ đi sau cụm từ.",
                cards=cards)
