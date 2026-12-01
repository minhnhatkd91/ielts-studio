"""16 original IELTS Reading exercises (12 Academic + 4 General Training) with evidence & Vietnamese notes."""

from __future__ import annotations

from typing import Any

from app.bank_data import vocab as _v

_TFNG = ["TRUE", "FALSE", "NOT GIVEN"]

_READINGS: list[dict[str, Any]] = [
    {
        "subtype": "Academic",
        "payload": {
            "title": "The Return of the Urban Beekeeper",
            "passage": (
                "A. For most of the twentieth century, beekeeping was considered a rural pursuit, practised by farmers and a small number of enthusiasts in the countryside. "
                "Over the past two decades, however, hives have appeared on the rooftops of offices, hotels and apartment blocks in cities such as London, Paris and Tokyo. "
                "In London alone, the number of registered hives more than doubled between 2008 and 2018.\n\n"
                "B. Supporters argue that cities can be surprisingly good places for bees. Parks, gardens and street trees offer a wide variety of flowering plants, "
                "and urban areas are largely free of agricultural pesticides. Honey produced in cities often has a complex flavour because bees collect nectar from hundreds of different plant species rather than a single crop.\n\n"
                "C. Yet not everyone welcomes the boom. Researchers at a leading botanical institute warned that the rapid growth in honeybee colonies may harm wild pollinators. "
                "A single hive can contain up to 50,000 insects, and where hives are densely concentrated, honeybees may compete with wild bees and butterflies for limited nectar and pollen.\n\n"
                "D. Conservation groups now encourage businesses and residents to plant pollinator-friendly flowers rather than installing more hives. Some companies have quietly replaced rooftop hives with wildflower roofs."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Beekeeping was traditionally associated with the countryside.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "beekeeping was considered a rural pursuit", "explanation_vi": "'rural pursuit' = hoạt động ở vùng nông thôn."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "The number of hives in Tokyo doubled between 2008 and 2018.", "options": _TFNG, "correct_answer": "NOT GIVEN", "evidence_quote": "In London alone, the number of registered hives more than doubled", "explanation_vi": "Chỉ có số liệu của London, không nói về Tokyo → NOT GIVEN."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Why can city honey have a complex flavour?", "options": ["A. Bees in cities are larger", "B. Bees visit many different plant species", "C. Rooftop hives are warmer", "D. Pesticides change the taste"], "correct_answer": "B. Bees visit many different plant species", "evidence_quote": "collect nectar from hundreds of different plant species", "explanation_vi": "Ong hút mật từ hàng trăm loài hoa khác nhau."},
                {"id": "4", "qtype": "Multiple Choice", "question": "What concern did the botanical researchers raise?", "options": ["A. City honey is unsafe", "B. Honeybees may compete with wild pollinators", "C. Hives are too expensive", "D. Urban bees make less honey"], "correct_answer": "B. Honeybees may compete with wild pollinators", "evidence_quote": "compete with wild bees and butterflies for limited nectar and pollen", "explanation_vi": "Ong mật cạnh tranh nguồn mật với ong hoang dã và bướm."},
                {"id": "5", "qtype": "Short Answer", "question": "How many insects can a single hive contain? (A NUMBER)", "options": [], "correct_answer": "50,000 / 50000", "evidence_quote": "contain up to 50,000 insects", "explanation_vi": "Con số 50,000 ở đoạn C."},
                {"id": "6", "qtype": "Short Answer", "question": "Some companies replaced rooftop hives with what? (TWO WORDS)", "options": [], "correct_answer": "wildflower roofs", "evidence_quote": "replaced rooftop hives with wildflower roofs", "explanation_vi": "Đoạn D: 'wildflower roofs'."},
            ],
            "key_vocab": [
                _v("pursuit", "/pəˈsjuːt/", "thú vui, hoạt động theo đuổi", "Cycling is a healthy pursuit.", "6.5+"),
                _v("pollinator", "/ˈpɒl.ɪ.neɪ.tər/", "loài thụ phấn", "Bees are vital pollinators.", "6.5+"),
                _v("pesticide", "/ˈpes.tɪ.saɪd/", "thuốc trừ sâu", "Organic farms avoid chemical pesticides.", "6.0+"),
                _v("compete", "/kəmˈpiːt/", "cạnh tranh", "Small shops compete with supermarkets.", "5.5+"),
            ],
        },
    },
    {
        "subtype": "Academic",
        "payload": {
            "title": "Sleep and the Teenage Brain",
            "passage": (
                "A. Parents have long complained that teenagers stay up late and are hard to wake in the morning. For years this was blamed on laziness or smartphones. "
                "Research since the 1990s, however, shows that biology plays a central role: during puberty, the body releases melatonin—the sleep hormone—roughly two hours later in the evening than in adults.\n\n"
                "B. Because of this body-clock shift, a 16-year-old may not feel sleepy until 11 p.m. Most teenagers need eight to ten hours of sleep, so early school start times leave them chronically sleep-deprived. "
                "Surveys in the United States found that fewer than one in four high-school students regularly get eight hours on school nights.\n\n"
                "C. Lack of sleep is linked to poor concentration, lower grades, anxiety and more road accidents among teenage drivers. When Seattle schools moved the start time from 7:50 a.m. to 8:45 a.m., students slept 34 minutes longer per night and their science grades rose.\n\n"
                "D. Critics point out that later start times can complicate parents' working hours and school bus schedules. Nevertheless, medical groups now recommend that secondary schools start no earlier than 8:30 a.m."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Scientists now believe teenage sleep patterns are mainly caused by smartphones.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "biology plays a central role", "explanation_vi": "Nghiên cứu cho thấy nguyên nhân chính là sinh học → FALSE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Teenagers release melatonin later in the evening than adults do.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "releases melatonin... roughly two hours later in the evening than in adults", "explanation_vi": "Đúng với đoạn A."},
                {"id": "3", "qtype": "Multiple Choice", "question": "What share of US high-school students regularly get eight hours of sleep on school nights?", "options": ["A. Over half", "B. About a third", "C. Fewer than a quarter", "D. Almost all"], "correct_answer": "C. Fewer than a quarter", "evidence_quote": "fewer than one in four", "explanation_vi": "'one in four' = 'a quarter' (1/4)."},
                {"id": "4", "qtype": "Multiple Choice", "question": "What happened when Seattle schools started later?", "options": ["A. Students went to bed much later", "B. Students slept longer and science grades improved", "C. Sports participation fell", "D. Bus costs doubled"], "correct_answer": "B. Students slept longer and science grades improved", "evidence_quote": "slept 34 minutes longer per night and their science grades rose", "explanation_vi": "Đoạn C nêu rõ hai kết quả này."},
                {"id": "5", "qtype": "Short Answer", "question": "How many minutes longer did Seattle students sleep? (A NUMBER)", "options": [], "correct_answer": "34 / thirty-four", "evidence_quote": "slept 34 minutes longer", "explanation_vi": "Con số 34 ở đoạn C."},
                {"id": "6", "qtype": "Short Answer", "question": "Medical groups recommend secondary schools start no earlier than what time?", "options": [], "correct_answer": "8:30 / 8:30 am / 8:30 a.m.", "evidence_quote": "start no earlier than 8:30 a.m.", "explanation_vi": "Đoạn D: 8:30 a.m."},
            ],
            "key_vocab": [
                _v("sleep-deprived", "/ˈsliːp dɪˌpraɪvd/", "thiếu ngủ", "Sleep-deprived workers make more mistakes.", "6.5+"),
                _v("concentration", "/ˌkɒn.sənˈtreɪ.ʃən/", "sự tập trung", "Noise breaks my concentration.", "6.0+"),
                _v("complicate", "/ˈkɒm.plɪ.keɪt/", "làm phức tạp thêm", "Bad weather complicated the rescue.", "6.5+"),
                _v("recommend", "/ˌrek.əˈmend/", "khuyến nghị", "Experts recommend daily exercise.", "5.5+"),
            ],
        },
    },
    {
        "subtype": "Academic",
        "payload": {
            "title": "Vertical Farming: Promise and Problems",
            "passage": (
                "A. By 2050 the world's population may reach ten billion, with around two thirds living in cities. Vertical farming—growing crops in stacked indoor layers under LED lights without soil—has been proposed as one way to produce food closer to consumers.\n\n"
                "B. Because indoor conditions are controlled, crops grow all year round and almost no pesticides are needed. Hydroponic systems keep roots in nutrient-rich water and can use up to 95 per cent less water than conventional farms because the water is recycled.\n\n"
                "C. However, high electricity bills for lighting and climate control remain a serious obstacle. Several well-funded companies went bankrupt after energy prices rose sharply. Currently, vertical farms focus mainly on fast-growing leafy greens and herbs such as lettuce and basil; staple crops like wheat and rice need too much space and energy to be profitable indoors.\n\n"
                "D. Experts think vertical farms will complement rather than replace traditional agriculture, especially when powered by solar panels or waste heat from nearby data centres."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Around two thirds of people are expected to live in cities by 2050.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "around two thirds living in cities", "explanation_vi": "Khớp trực tiếp đoạn A."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "All vertical farms currently run on solar energy.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "especially when powered by solar panels", "explanation_vi": "Chưa phải tất cả đều dùng điện mặt trời (còn gặp vấn đề giá điện cao ở đoạn C) → FALSE."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Why do hydroponic systems save water?", "options": ["A. Plants need less water indoors", "B. The water is recycled", "C. Rainwater is stored", "D. Soil holds moisture"], "correct_answer": "B. The water is recycled", "evidence_quote": "because the water is recycled", "explanation_vi": "Nước được tái tuần hoàn."},
                {"id": "4", "qtype": "Multiple Choice", "question": "Which crops are most commonly grown in vertical farms today?", "options": ["A. Wheat and rice", "B. Fruit trees", "C. Leafy greens and herbs", "D. Potatoes"], "correct_answer": "C. Leafy greens and herbs", "evidence_quote": "focus mainly on fast-growing leafy greens and herbs", "explanation_vi": "Rau ăn lá và thảo mộc; lúa mì & gạo là bẫy."},
                {"id": "5", "qtype": "Short Answer", "question": "What rose sharply and pushed several companies into bankruptcy? (TWO WORDS)", "options": [], "correct_answer": "energy prices", "evidence_quote": "after energy prices rose sharply", "explanation_vi": "Đoạn C: 'energy prices'."},
                {"id": "6", "qtype": "Short Answer", "question": "Waste heat from which nearby facilities can be used? (TWO WORDS)", "options": [], "correct_answer": "data centres / data centers", "evidence_quote": "waste heat from nearby data centres", "explanation_vi": "Đoạn D: 'data centres'."},
            ],
            "key_vocab": [
                _v("conventional", "/kənˈven.ʃən.əl/", "truyền thống, thông thường", "Conventional farming uses large fields.", "6.5+"),
                _v("obstacle", "/ˈɒb.stə.kəl/", "trở ngại", "High cost is the main obstacle.", "6.0+"),
                _v("profitable", "/ˈprɒf.ɪ.tə.bəl/", "có lãi", "The café became profitable within a year.", "6.0+"),
                _v("complement", "/ˈkɒm.plɪ.ment/", "bổ sung cho", "Online tools complement classroom study.", "7.0+"),
            ],
        },
    },
    {
        "subtype": "Academic",
        "payload": {
            "title": "Why Cities Are Planting More Trees",
            "passage": (
                "A. Summer temperatures in large cities are often three to five degrees Celsius higher than in surrounding rural areas—a phenomenon known as the urban heat island effect. Dark roads, concrete buildings and car engines absorb and release heat long after sunset.\n\n"
                "B. One of the most affordable ways to cool cities is planting street trees. Tree canopies shade pavements and buildings, while leaves release water vapour that cools the air naturally. Studies in Melbourne showed that tree-lined streets can be up to four degrees cooler on hot afternoons than bare streets nearby.\n\n"
                "C. Urban trees offer other benefits too. Their roots absorb rainwater, reducing the risk of flash floods during heavy storms, and their leaves trap dust and harmful air particles. Residents living near green streets also report lower stress levels and walk outdoors more often.\n\n"
                "D. However, city trees face harsh conditions: compacted soil, road salt and limited space for roots. As a result, many newly planted trees die within five years unless cities choose hardy species and invest in regular watering."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Cities are usually cooler than nearby rural areas in summer.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "three to five degrees Celsius higher than in surrounding rural areas", "explanation_vi": "Thành phố nóng HƠN vùng nông thôn 3–5 độ → FALSE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Melbourne has planted over one million trees since 2010.", "options": _TFNG, "correct_answer": "NOT GIVEN", "evidence_quote": "Studies in Melbourne showed that tree-lined streets can be up to four degrees cooler", "explanation_vi": "Không có số liệu về số cây Melbourne đã trồng → NOT GIVEN."},
                {"id": "3", "qtype": "Multiple Choice", "question": "How do tree roots help during heavy storms?", "options": ["A. They block wind", "B. They absorb rainwater and lower flood risk", "C. They break up concrete", "D. They produce shade"], "correct_answer": "B. They absorb rainwater and lower flood risk", "evidence_quote": "Their roots absorb rainwater, reducing the risk of flash floods", "explanation_vi": "Rễ cây thấm nước mưa giúp giảm lũ quét."},
                {"id": "4", "qtype": "Multiple Choice", "question": "Why do many newly planted city trees die within five years?", "options": ["A. People cut them down", "B. Harsh soil conditions and lack of regular watering", "C. There is too much rain", "D. Birds damage the leaves"], "correct_answer": "B. Harsh soil conditions and lack of regular watering", "evidence_quote": "compacted soil, road salt... unless cities choose hardy species and invest in regular watering", "explanation_vi": "Đoạn D nêu điều kiện đất nén chặt, muối đường và thiếu tưới nước."},
                {"id": "5", "qtype": "Short Answer", "question": "What is the higher temperature in cities compared to rural areas called? (FOUR WORDS / THREE WORDS)", "options": [], "correct_answer": "urban heat island / urban heat island effect", "evidence_quote": "known as the urban heat island effect", "explanation_vi": "Đoạn A: 'urban heat island effect'."},
                {"id": "6", "qtype": "Short Answer", "question": "Up to how many degrees cooler were tree-lined streets in Melbourne? (A NUMBER)", "options": [], "correct_answer": "4 / four", "evidence_quote": "up to four degrees cooler", "explanation_vi": "Đoạn B: 4 độ."},
            ],
            "key_vocab": [
                _v("phenomenon", "/fəˈnɒm.ɪ.nən/", "hiện tượng", "Global warming is a worldwide phenomenon.", "6.5+"),
                _v("absorb", "/əbˈzɔːb/", "hấp thụ", "Plants absorb carbon dioxide.", "6.0+"),
                _v("affordable", "/əˈfɔː.də.bəl/", "giá cả phải chăng", "Public buses provide affordable travel.", "6.0+"),
                _v("harsh", "/hɑːʃ/", "khắc nghiệt", "Desert plants survive in harsh climates.", "6.5+"),
            ],
        },
    },
    {
        "subtype": "Academic",
        "payload": {
            "title": "The Science of Coffee and Alertness",
            "passage": (
                "A. Coffee is one of the most widely consumed drinks on Earth, with more than two billion cups drunk every day. Its popularity is largely due to caffeine, a natural stimulant found in coffee beans, tea leaves and cacao.\n\n"
                "B. Caffeine does not actually give the brain new energy. Instead, it blocks receptors for adenosine, a chemical that builds up in the brain throughout the day and signals that it is time to sleep. With adenosine blocked, people feel more alert for several hours.\n\n"
                "C. Moderate coffee intake—around two to three cups a day—has been associated in several large studies with improved reaction time and a slightly lower risk of type 2 diabetes. However, timing matters. Because caffeine has a half-life of roughly five hours, drinking a strong coffee at 4 p.m. means half of that caffeine may still be active at 9 p.m., making deep sleep harder to reach.\n\n"
                "D. Sleep specialists therefore suggest enjoying coffee in the morning and switching to water or herbal tea after early afternoon, especially for people who wake up feeling tired."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Caffeine works by creating brand-new energy inside brain cells.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "Caffeine does not actually give the brain new energy", "explanation_vi": "Caffeine không tạo năng lượng mới mà chặn tín hiệu buồn ngủ adenosine → FALSE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "More than two billion cups of coffee are consumed worldwide each day.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "more than two billion cups drunk every day", "explanation_vi": "Khớp đoạn A."},
                {"id": "3", "qtype": "Multiple Choice", "question": "What is the role of adenosine in the brain?", "options": ["A. It makes people feel hungry", "B. It signals that the body needs sleep", "C. It improves eyesight", "D. It destroys caffeine"], "correct_answer": "B. It signals that the body needs sleep", "evidence_quote": "signals that it is time to sleep", "explanation_vi": "Adenosine tích tụ dần và báo hiệu buồn ngủ."},
                {"id": "4", "qtype": "Multiple Choice", "question": "Why can drinking coffee at 4 p.m. disturb sleep?", "options": ["A. Coffee raises body temperature", "B. Half the caffeine can still be active five hours later", "C. Afternoon coffee contains more sugar", "D. It causes headaches"], "correct_answer": "B. Half the caffeine can still be active five hours later", "evidence_quote": "half-life of roughly five hours... still be active at 9 p.m.", "explanation_vi": "Chu kỳ bán rã khoảng 5 tiếng nên đến 9 giờ tối vẫn còn nửa lượng caffeine."},
                {"id": "5", "qtype": "Short Answer", "question": "What chemical's receptors does caffeine block? (ONE WORD)", "options": [], "correct_answer": "adenosine", "evidence_quote": "blocks receptors for adenosine", "explanation_vi": "Đoạn B: 'adenosine'."},
                {"id": "6", "qtype": "Short Answer", "question": "What drinks do specialists recommend after early afternoon? (water or TWO WORDS)", "options": [], "correct_answer": "herbal tea", "evidence_quote": "switching to water or herbal tea", "explanation_vi": "Đoạn D: 'herbal tea'."},
            ],
            "key_vocab": [
                _v("consume", "/kənˈsjuːm/", "tiêu thụ", "People consume more sugar than before.", "6.0+"),
                _v("alert", "/əˈlɜːt/", "tỉnh táo", "A short walk helps me stay alert.", "6.0+"),
                _v("moderate", "/ˈmɒd.ər.ət/", "vừa phải, điều độ", "Moderate exercise benefits everyone.", "6.5+"),
                _v("specialist", "/ˈspeʃ.əl.ɪst/", "chuyên gia", "You should consult a sleep specialist.", "5.5+"),
            ],
        },
    },
    {
        "subtype": "Academic",
        "payload": {
            "title": "How Public Libraries Are Reinventing Themselves",
            "passage": (
                "A. When e-books and smartphones became widespread in the early 2000s, many commentators predicted that public libraries would quickly disappear. Why walk to a building to borrow printed books when millions of texts are available online?\n\n"
                "B. Instead of closing, however, successful libraries have expanded their role. Today, many serve as free community hubs offering high-speed Wi-Fi, quiet co-working desks, language conversation clubs and basic computer classes for older residents.\n\n"
                "C. Some cities have gone even further by creating \"libraries of things\", where members can borrow useful items such as sewing machines, musical instruments or DIY tools instead of buying equipment they only need once a year. In Helsinki, the central library Oodi includes recording studios, 3D printers and play areas for young children, attracting over two million visits annually.\n\n"
                "D. Librarians say that printed books remain at the heart of the service—especially for children and families—but providing free, welcoming public space where nobody is expected to buy anything has become just as valuable."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Some people once believed digital technology would cause public libraries to vanish.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "many commentators predicted that public libraries would quickly disappear", "explanation_vi": "'vanish' = 'disappear'."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Oodi library in Helsinki charges a monthly fee for 3D printers.", "options": _TFNG, "correct_answer": "NOT GIVEN", "evidence_quote": "includes recording studios, 3D printers and play areas", "explanation_vi": "Bài không nhắc có thu phí máy in 3D hay không → NOT GIVEN."},
                {"id": "3", "qtype": "Multiple Choice", "question": "What can members borrow from a 'library of things'?", "options": ["A. Only rare books", "B. Practical equipment like tools and sewing machines", "C. Cars and bicycles only", "D. Food and clothes"], "correct_answer": "B. Practical equipment like tools and sewing machines", "evidence_quote": "sewing machines, musical instruments or DIY tools", "explanation_vi": "Đoạn C liệt kê máy may, nhạc cụ, dụng cụ sửa chữa."},
                {"id": "4", "qtype": "Multiple Choice", "question": "According to paragraph D, what is a key value of modern libraries?", "options": ["A. Selling cheap coffee", "B. Offering free public space with no pressure to spend money", "C. Replacing all printed books", "D. Hosting exams"], "correct_answer": "B. Offering free public space with no pressure to spend money", "evidence_quote": "free, welcoming public space where nobody is expected to buy anything", "explanation_vi": "Không gian công cộng miễn phí không cần mua gì."},
                {"id": "5", "qtype": "Short Answer", "question": "What is the name of the central library in Helsinki? (ONE WORD)", "options": [], "correct_answer": "Oodi", "evidence_quote": "the central library Oodi", "explanation_vi": "Tên thư viện là Oodi."},
                {"id": "6", "qtype": "Short Answer", "question": "Over how many visits does Oodi attract each year? (TWO WORDS)", "options": [], "correct_answer": "two million / 2 million", "evidence_quote": "attracting over two million visits annually", "explanation_vi": "'annually' = 'each year' → two million."},
            ],
            "key_vocab": [
                _v("widespread", "/ˌwaɪdˈspred/", "phổ biến rộng rãi", "Smartphone use is now widespread.", "6.5+"),
                _v("predict", "/prɪˈdɪkt/", "dự đoán", "Experts predict warmer summers.", "5.5+"),
                _v("annually", "/ˈæn.ju.ə.li/", "hằng năm", "The festival attracts 50,000 visitors annually.", "6.0+"),
                _v("hub", "/hʌb/", "trung tâm kết nối", "The café became a hub for local artists.", "6.5+"),
            ],
        },
    },
    {
        "subtype": "Academic",
        "payload": {
            "title": "The Rise of E-Bikes in Commuting",
            "passage": (
                "A. Electric bicycles, or e-bikes, look much like ordinary bicycles but include a small battery and motor that assist the rider while pedalling. Over the last decade, sales have surged across Europe and Asia, outpacing sales of electric cars in several countries.\n\n"
                "B. Their appeal is practical. Many people avoid cycling to work because of steep hills, long distances or the worry of arriving sweaty. With electric assistance, riders can cover ten kilometres effortlessly while still getting light aerobic exercise—research in Norway found that e-bike commuters actually cycled more often and further than regular cyclists.\n\n"
                "C. From an environmental standpoint, replacing short car journeys with e-bike rides sharply cuts carbon emissions and eases parking shortages in crowded centres. An e-bike battery uses a tiny fraction of the raw materials required for an electric car battery.\n\n"
                "D. Still, challenges remain. Safe, separated cycle lanes are essential because e-bikes travel faster than traditional bikes, and low-quality batteries sold online have raised fire-safety concerns, prompting governments to tighten product standards."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "E-bike riders do not need to pedal at all.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "assist the rider while pedalling", "explanation_vi": "Động cơ chỉ hỗ trợ KHI người dùng đạp xe → FALSE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "In Norway, e-bike commuters cycled further than regular cyclists.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "cycled more often and further than regular cyclists", "explanation_vi": "Đúng với nghiên cứu ở Na Uy (đoạn B)."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Why do many commuters previously avoid ordinary bicycles?", "options": ["A. Bicycles are illegal in city centres", "B. Hills, distance and arriving sweaty", "C. Bicycles are too fast", "D. Batteries are expensive"], "correct_answer": "B. Hills, distance and arriving sweaty", "evidence_quote": "steep hills, long distances or the worry of arriving sweaty", "explanation_vi": "Đoạn B nêu đúng 3 lý do này."},
                {"id": "4", "qtype": "Multiple Choice", "question": "What safety issue has prompted stricter government standards?", "options": ["A. Heavy bike frames", "B. Fire risks from low-quality batteries", "C. Loud motors", "D. Small wheels"], "correct_answer": "B. Fire risks from low-quality batteries", "evidence_quote": "low-quality batteries sold online have raised fire-safety concerns", "explanation_vi": "Pin kém chất lượng bán online gây nguy cơ cháy nổ."},
                {"id": "5", "qtype": "Short Answer", "question": "In several countries, e-bike sales have grown faster than sales of what? (TWO WORDS)", "options": [], "correct_answer": "electric cars", "evidence_quote": "outpacing sales of electric cars", "explanation_vi": "'outpacing' = tăng nhanh hơn → 'electric cars'."},
                {"id": "6", "qtype": "Short Answer", "question": "What kind of lanes are essential for e-bike safety? (TWO WORDS)", "options": [], "correct_answer": "cycle lanes / separated lanes", "evidence_quote": "Safe, separated cycle lanes are essential", "explanation_vi": "Đoạn D: 'cycle lanes'."},
            ],
            "key_vocab": [
                _v("surge", "/sɜːdʒ/", "tăng vọt", "Online shopping surged during the holidays.", "6.5+"),
                _v("effortlessly", "/ˈef.ət.ləs.li/", "một cách nhẹ nhàng, dễ dàng", "She climbed the hill effortlessly.", "6.5+"),
                _v("standpoint", "/ˈstænd.pɔɪnt/", "góc nhìn, quan điểm", "From a financial standpoint, the plan works.", "7.0+"),
                _v("prompt", "/prɒmpt/", "thúc đẩy, khiến cho", "The accident prompted new safety laws.", "7.0+"),
            ],
        },
    },
    {
        "subtype": "Academic",
        "payload": {
            "title": "Why Writing Notes by Hand Helps Memory",
            "passage": (
                "A. Walk into almost any university lecture hall today and you will hear the steady clicking of laptop keyboards. Typing is undeniably faster than handwriting, allowing students to record almost every word a lecturer says.\n\n"
                "B. Surprisingly, however, speed may be a disadvantage when it comes to learning. In a well-known series of experiments by psychologists Pam Mueller and Daniel Oppenheimer, students who took notes on laptops wrote far more words than those using pen and paper, yet performed worse on questions requiring them to explain concepts in their own words.\n\n"
                "C. The researchers concluded that because handwriting is slower, students cannot copy sentences verbatim. Instead, they must listen actively, decide which ideas matter most and summarise them in shorter phrases. This deeper mental processing strengthens memory far more effectively than mindless typing.\n\n"
                "D. That does not mean laptops should be banned. Digital notes are easy to search, edit and back up. A practical compromise is to take brief handwritten notes during lectures and later type a clean summary—combining active learning with convenient revision."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Students using laptops wrote fewer words than students writing by hand.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "wrote far more words than those using pen and paper", "explanation_vi": "Sinh viên gõ máy viết NHIỀU từ hơn → FALSE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Handwriting forces students to summarise key ideas rather than copy word for word.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "cannot copy sentences verbatim... summarise them in shorter phrases", "explanation_vi": "'verbatim' = 'word for word' → TRUE."},
                {"id": "3", "qtype": "Multiple Choice", "question": "On which type of questions did laptop users perform worse?", "options": ["A. Spelling tests", "B. Questions requiring conceptual explanation", "C. Maths calculations", "D. Listening tests"], "correct_answer": "B. Questions requiring conceptual explanation", "evidence_quote": "requiring them to explain concepts in their own words", "explanation_vi": "Câu hỏi yêu cầu hiểu và giải thích khái niệm."},
                {"id": "4", "qtype": "Multiple Choice", "question": "What compromise is suggested in paragraph D?", "options": ["A. Stop taking notes completely", "B. Ban laptops from universities", "C. Take handwritten notes first, then type a clean summary later", "D. Record lectures and never review"], "correct_answer": "C. Take handwritten notes first, then type a clean summary later", "evidence_quote": "take brief handwritten notes during lectures and later type a clean summary", "explanation_vi": "Kết hợp ghi tay trên lớp rồi gõ tóm tắt lại để ôn."},
                {"id": "5", "qtype": "Short Answer", "question": "What advantage of typing makes it easy to record almost every word? (ONE WORD)", "options": [], "correct_answer": "speed / faster", "evidence_quote": "Typing is undeniably faster... speed may be a disadvantage", "explanation_vi": "Tốc độ gõ nhanh ('speed')."},
                {"id": "6", "qtype": "Short Answer", "question": "Digital notes are easy to search, edit and what else? (TWO WORDS)", "options": [], "correct_answer": "back up", "evidence_quote": "easy to search, edit and back up", "explanation_vi": "Đoạn D: 'back up' (sao lưu)."},
            ],
            "key_vocab": [
                _v("undeniably", "/ˌʌn.dɪˈnaɪ.ə.bli/", "không thể phủ nhận", "English is undeniably useful for travel.", "7.0+"),
                _v("verbatim", "/vɜːˈbeɪ.tɪm/", "nguyên văn từng chữ", "Do not copy the textbook verbatim.", "7.5+"),
                _v("summarise", "/ˈsʌm.ə.raɪz/", "tóm tắt", "Summarise the main points in two lines.", "5.5+"),
                _v("compromise", "/ˈkɒm.prə.maɪz/", "sự dung hòa, thỏa hiệp", "We reached a fair compromise.", "6.5+"),
            ],
        },
    },
    {
        "subtype": "Academic",
        "payload": {
            "title": "Microplastics in the Ocean",
            "passage": (
                "A. Plastic transformed modern life because it is cheap, lightweight and durable. Yet that very durability creates a massive environmental headache: plastic does not biodegrade like wood or paper. Instead, sunlight and ocean waves gradually break large items down into tiny fragments smaller than five millimetres, known as microplastics.\n\n"
                "B. Microplastics enter the sea from many sources, including discarded bottles, worn car tyres and synthetic clothing fibres released during machine washing. Because they are so small, filter-feeding fish and shellfish easily swallow them along with plankton.\n\n"
                "C. Once inside marine animals, microplastics can block digestive systems and carry toxic chemicals up the food chain. Scientists have now detected microplastic particles in sea salt, bottled water and even remote Arctic snow.\n\n"
                "D. Cleaning microscopic particles out of the open ocean is practically impossible. Experts therefore agree that the only realistic solution is stopping plastic at the source: reducing single-use packaging, installing fibre filters in washing machines and designing materials that break down safely."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Microplastics are plastic pieces smaller than five millimetres.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "tiny fragments smaller than five millimetres, known as microplastics", "explanation_vi": "Định nghĩa trực tiếp ở đoạn A."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Microplastics have not yet been found in the Arctic.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "detected microplastic particles... even remote Arctic snow", "explanation_vi": "Đã phát hiện trong tuyết ở Bắc Cực → FALSE."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Which everyday household activity releases synthetic fibres into water?", "options": ["A. Cooking rice", "B. Machine washing clothes", "C. Ironing shirts", "D. Vacuuming carpets"], "correct_answer": "B. Machine washing clothes", "evidence_quote": "synthetic clothing fibres released during machine washing", "explanation_vi": "Giặt quần áo sợi tổng hợp bằng máy giặt."},
                {"id": "4", "qtype": "Multiple Choice", "question": "Why do experts focus on stopping plastic at the source?", "options": ["A. Ocean clean-up ships are too noisy", "B. Removing tiny particles from the open ocean is nearly impossible", "C. Plastic sinks immediately", "D. Fish prefer plastic"], "correct_answer": "B. Removing tiny particles from the open ocean is nearly impossible", "evidence_quote": "Cleaning microscopic particles out of the open ocean is practically impossible", "explanation_vi": "Không thể vớt hết hạt vi nhựa ngoài đại dương."},
                {"id": "5", "qtype": "Short Answer", "question": "What two natural forces break large plastics into microplastics? (sunlight and ONE WORD)", "options": [], "correct_answer": "waves / ocean waves", "evidence_quote": "sunlight and ocean waves gradually break large items down", "explanation_vi": "Ánh nắng và sóng biển."},
                {"id": "6", "qtype": "Short Answer", "question": "Where could fibre filters be installed to reduce microplastics? (TWO WORDS)", "options": [], "correct_answer": "washing machines", "evidence_quote": "installing fibre filters in washing machines", "explanation_vi": "Đoạn D: 'washing machines'."},
            ],
            "key_vocab": [
                _v("durable", "/ˈdʒʊə.rə.bəl/", "bền bỉ", "This backpack is lightweight and durable.", "6.0+"),
                _v("discarded", "/dɪˈskɑː.dɪd/", "bị vứt bỏ", "Volunteers collected discarded bottles on the beach.", "6.5+"),
                _v("detect", "/dɪˈtekt/", "phát hiện ra", "The test can detect early signs of disease.", "6.0+"),
                _v("realistic", "/ˌrɪəˈlɪs.tɪk/", "thực tế, khả thi", "Set a realistic study goal.", "5.5+"),
            ],
        },
    },
    {
        "subtype": "Academic",
        "payload": {
            "title": "The History of Paper Money",
            "passage": (
                "A. For thousands of years, trade relied on metal coins made of gold, silver or copper. While coins were trusted because the metal itself had value, carrying large amounts across long distances was heavy and dangerous for merchants.\n\n"
                "B. During the Tang and Song dynasties in China—over a thousand years ago—merchants began depositing heavy copper coins with trusted agents in exchange for written receipts. People soon realised these paper receipts could be traded directly, giving birth to the world's first paper currency, known as 'jiaozi'.\n\n"
                "C. When the Venetian traveller Marco Polo visited China in the thirteenth century, he was amazed that citizens accepted stamped pieces of mulberry bark in place of gold. Europe did not adopt banknotes widely until the seventeenth century, when banks in Sweden and England began issuing printed notes.\n\n"
                "D. Today, physical banknotes themselves are declining as contactless cards and mobile wallets dominate daily payments. Yet the core idea behind paper money remains unchanged: currency works because society agrees to trust it."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Paper money was invented in Europe before China.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "giving birth to the world's first paper currency... Europe did not adopt banknotes widely until the seventeenth century", "explanation_vi": "Trung Quốc có tiền giấy trước châu Âu hàng trăm năm → FALSE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Marco Polo was surprised by the use of paper money in China.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "he was amazed that citizens accepted stamped pieces of mulberry bark", "explanation_vi": "'amazed' = 'surprised'."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Why did Chinese merchants start using paper receipts?", "options": ["A. Metal mines ran dry", "B. Carrying heavy coins on long trips was difficult and risky", "C. Paper looked prettier", "D. Coins were banned"], "correct_answer": "B. Carrying heavy coins on long trips was difficult and risky", "evidence_quote": "carrying large amounts across long distances was heavy and dangerous", "explanation_vi": "Mang tiền xu nặng và nguy hiểm khi đi xa."},
                {"id": "4", "qtype": "Multiple Choice", "question": "What makes any currency work, according to paragraph D?", "options": ["A. Gold reserves only", "B. Public trust", "C. Bright colours", "D. Mobile phones"], "correct_answer": "B. Public trust", "evidence_quote": "currency works because society agrees to trust it", "explanation_vi": "Niềm tin của xã hội."},
                {"id": "5", "qtype": "Short Answer", "question": "What was the name of the world's first paper currency? (ONE WORD)", "options": [], "correct_answer": "jiaozi", "evidence_quote": "known as 'jiaozi'", "explanation_vi": "Đoạn B: 'jiaozi'."},
                {"id": "6", "qtype": "Short Answer", "question": "Which two European countries are mentioned as issuing banknotes in the 17th century?", "options": [], "correct_answer": "Sweden and England", "evidence_quote": "banks in Sweden and England began issuing printed notes", "explanation_vi": "Thụy Điển và Anh."},
            ],
            "key_vocab": [
                _v("merchant", "/ˈmɜː.tʃənt/", "thương nhân", "Merchants travelled along the Silk Road.", "6.0+"),
                _v("deposit", "/dɪˈpɒz.ɪt/", "gửi (tiền/tài sản)", "You can deposit cash at the ATM.", "6.0+"),
                _v("adopt", "/əˈdɒpt/", "áp dụng, đón nhận", "Many shops adopted digital payments.", "6.0+"),
                _v("dominate", "/ˈdɒm.ɪ.neɪt/", "chiếm ưu thế", "Mobile apps now dominate daily banking.", "6.5+"),
            ],
        },
    },
    {
        "subtype": "Academic",
        "payload": {
            "title": "Why Walking Boosts Creative Thinking",
            "passage": (
                "A. Many famous writers and thinkers—from Charles Darwin to Steve Jobs—were known for taking long daily walks whenever they faced a tricky problem. For centuries this habit was treated as personal quirk rather than science.\n\n"
                "B. In 2014, researchers Marily Oppezzo and Daniel Schwartz at Stanford University put the idea to the test. Participants were asked to think of unusual uses for everyday objects such as a button or a tyre. Those who walked—either outdoors or on an indoor treadmill—produced about 60 per cent more creative ideas than those who remained seated.\n\n"
                "C. Interestingly, walking helped open-ended \"divergent\" thinking (generating many new ideas), but did not improve tasks that had only one single correct answer, such as solving a strict logic puzzle. Even better, the creative boost lasted briefly after participants sat back down.\n\n"
                "D. You do not need an intense workout to benefit: a gentle ten-minute stroll is enough. When you feel stuck on an essay or project, stepping away from the screen for a short walk may be the simplest way to unlock fresh ideas."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Walking only boosted creativity when participants walked outdoors.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "either outdoors or on an indoor treadmill", "explanation_vi": "Đi bộ trên máy chạy trong nhà cũng tăng sáng tạo → FALSE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Walking improved performance on strict single-answer logic puzzles.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "did not improve tasks that had only one single correct answer", "explanation_vi": "Không cải thiện bài chỉ có 1 đáp án duy nhất → FALSE."},
                {"id": "3", "qtype": "Multiple Choice", "question": "By roughly how much did walking increase creative ideas in the Stanford study?", "options": ["A. 10%", "B. 30%", "C. 60%", "D. 100%"], "correct_answer": "C. 60%", "evidence_quote": "produced about 60 per cent more creative ideas", "explanation_vi": "Tăng khoảng 60%."},
                {"id": "4", "qtype": "Multiple Choice", "question": "What kind of walk is enough to gain the benefit?", "options": ["A. Running a marathon", "B. A gentle ten-minute walk", "C. Climbing a steep mountain", "D. Two hours of gym training"], "correct_answer": "B. A gentle ten-minute walk", "evidence_quote": "a gentle ten-minute stroll is enough", "explanation_vi": "'stroll' = đi dạo nhẹ nhàng."},
                {"id": "5", "qtype": "Short Answer", "question": "What kind of thinking generates many open-ended ideas? (ONE WORD)", "options": [], "correct_answer": "divergent", "evidence_quote": "open-ended 'divergent' thinking", "explanation_vi": "Đoạn C: 'divergent' (tư duy phân kỳ)."},
                {"id": "6", "qtype": "Short Answer", "question": "Where did the researchers conduct the 2014 study? (TWO WORDS)", "options": [], "correct_answer": "Stanford University", "evidence_quote": "at Stanford University", "explanation_vi": "Đại học Stanford."},
            ],
            "key_vocab": [
                _v("boost", "/buːst/", "thúc đẩy, tăng cường", "A good breakfast boosts your energy.", "5.5+"),
                _v("participant", "/pɑːˈtɪs.ɪ.pənt/", "người tham gia", "Every participant completed the survey.", "6.0+"),
                _v("stroll", "/strəʊl/", "cuộc đi dạo nhẹ nhàng", "We went for a stroll in the park.", "6.0+"),
                _v("unlock", "/ʌnˈlɒk/", "mở khóa, khơi thông", "Reading unlocks new perspectives.", "6.0+"),
            ],
        },
    },
    {
        "subtype": "Academic",
        "payload": {
            "title": "Coral Reefs and Heatwaves",
            "passage": (
                "A. Although coral reefs cover less than one per cent of the ocean floor, they support roughly a quarter of all marine species. Reefs also protect coastal towns from storm waves and provide income through fishing and tourism.\n\n"
                "B. Corals get their bright colours and most of their food from microscopic algae living inside their tissues. When ocean temperatures rise by even one or two degrees for several weeks, stressed corals expel these algae and turn white—a process called coral bleaching.\n\n"
                "C. Bleached corals are not immediately dead, and they can recover if waters cool quickly. However, repeated marine heatwaves leave reefs little time to heal, causing widespread coral loss in regions such as Australia's Great Barrier Reef.\n\n"
                "D. Marine biologists are testing innovative ways to help reefs survive, including breeding heat-tolerant corals in underwater nurseries and reducing coastal pollution. Still, scientists stress that cutting global greenhouse gas emissions remains essential for the long-term survival of reefs."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Coral reefs cover around 25 per cent of the ocean floor.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "cover less than one per cent of the ocean floor, they support roughly a quarter of all marine species", "explanation_vi": "Bẫy đảo số liệu: rạn san hô chiếm dưới 1% đáy biển nhưng nuôi 25% loài biển → FALSE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "A bleached coral can sometimes recover if the water cools down soon enough.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "they can recover if waters cool quickly", "explanation_vi": "Đoạn C xác nhận điều này → TRUE."},
                {"id": "3", "qtype": "Multiple Choice", "question": "What causes corals to turn white during bleaching?", "options": ["A. Lack of salt", "B. Stressed corals push out the tiny algae living inside them", "C. Too many fish", "D. Cold currents"], "correct_answer": "B. Stressed corals push out the tiny algae living inside them", "evidence_quote": "stressed corals expel these algae and turn white", "explanation_vi": "'expel' = 'push out' (đẩy tảo ra ngoài)."},
                {"id": "4", "qtype": "Multiple Choice", "question": "What do scientists say is essential in the long term?", "options": ["A. Banning swimming", "B. Cutting global greenhouse gas emissions", "C. Painting corals", "D. Moving fish to aquariums"], "correct_answer": "B. Cutting global greenhouse gas emissions", "evidence_quote": "cutting global greenhouse gas emissions remains essential", "explanation_vi": "Giảm phát thải khí nhà kính toàn cầu."},
                {"id": "5", "qtype": "Short Answer", "question": "What gives corals their bright colours and most of their food? (TWO WORDS)", "options": [], "correct_answer": "microscopic algae / algae", "evidence_quote": "from microscopic algae living inside their tissues", "explanation_vi": "Tảo siêu nhỏ ('microscopic algae')."},
                {"id": "6", "qtype": "Short Answer", "question": "Where are biologists breeding heat-tolerant corals? (TWO WORDS)", "options": [], "correct_answer": "underwater nurseries", "evidence_quote": "in underwater nurseries", "explanation_vi": "Đoạn D: 'underwater nurseries'."},
            ],
            "key_vocab": [
                _v("marine", "/məˈriːn/", "thuộc về biển", "Oil spills threaten marine life.", "6.0+"),
                _v("expel", "/ɪkˈspel/", "đẩy ra, thải ra", "Stressed corals expel their algae.", "7.0+"),
                _v("recover", "/rɪˈkʌv.ər/", "hồi phục", "It takes years for a forest to recover.", "5.5+"),
                _v("emissions", "/ɪˈmɪʃ.ənz/", "khí thải", "Electric buses help cut carbon emissions.", "6.0+"),
            ],
        },
    },
    {
        "subtype": "Academic",
        "payload": {
            "title": "The Power of Habit Loops",
            "passage": (
                "A. Studies suggest that more than 40 per cent of the actions we perform every day are not conscious decisions, but habits. From brushing our teeth to checking our phones after waking up, habits allow the brain to save effort for harder problems.\n\n"
                "B. Psychologists describe every habit as a three-part loop: a cue (trigger), a routine (action) and a reward. For example, feeling bored while studying (cue) leads a student to open social media (routine), providing a quick burst of entertainment (reward).\n\n"
                "C. Because the brain craves the reward, simply telling yourself \"I will stop doing this\" rarely works for long. A far more effective strategy is keeping the same cue and reward while replacing the routine—for instance, taking a two-minute stretch or drinking water whenever boredom hits.\n\n"
                "D. Forming a new habit also becomes much easier when you make it tiny and obvious: leaving a book on your pillow or putting running shoes next to the door removes friction and makes starting almost automatic."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Over 40 per cent of daily human actions are habits rather than deliberate choices.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "more than 40 per cent of the actions... are not conscious decisions, but habits", "explanation_vi": "'deliberate choices' = 'conscious decisions' → TRUE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "It always takes exactly 21 days to build a new habit.", "options": _TFNG, "correct_answer": "NOT GIVEN", "evidence_quote": "", "explanation_vi": "Bài không nhắc đến số ngày 21 → NOT GIVEN."},
                {"id": "3", "qtype": "Multiple Choice", "question": "What are the three parts of a habit loop?", "options": ["A. Plan, effort, success", "B. Cue, routine, reward", "C. Stress, sleep, diet", "D. Idea, goal, deadline"], "correct_answer": "B. Cue, routine, reward", "evidence_quote": "a cue (trigger), a routine (action) and a reward", "explanation_vi": "Tín hiệu – Thói quen – Phần thưởng."},
                {"id": "4", "qtype": "Multiple Choice", "question": "Why does leaving running shoes by the door help?", "options": ["A. It makes shoes last longer", "B. It removes friction and makes starting easier", "C. It reminds neighbours to run", "D. It saves closet space"], "correct_answer": "B. It removes friction and makes starting easier", "evidence_quote": "removes friction and makes starting almost automatic", "explanation_vi": "Giảm trở ngại ban đầu để bắt đầu dễ dàng hơn."},
                {"id": "5", "qtype": "Short Answer", "question": "What is another word used in paragraph B for 'cue'? (ONE WORD)", "options": [], "correct_answer": "trigger", "evidence_quote": "a cue (trigger)", "explanation_vi": "Đoạn B ghi chú: 'trigger'."},
                {"id": "6", "qtype": "Short Answer", "question": "In the example, what cue causes the student to open social media? (TWO WORDS)", "options": [], "correct_answer": "feeling bored / boredom", "evidence_quote": "feeling bored while studying (cue)", "explanation_vi": "Cảm giác buồn chán ('feeling bored')."},
            ],
            "key_vocab": [
                _v("conscious", "/ˈkɒn.ʃəs/", "có ý thức, chủ ý", "Make a conscious effort to listen.", "6.5+"),
                _v("trigger", "/ˈtrɪɡ.ər/", "tác nhân kích hoạt", "Stress can be a trigger for overeating.", "6.5+"),
                _v("strategy", "/ˈstræt.ə.dʒi/", "chiến lược", "Use a clear strategy for Reading.", "6.0+"),
                _v("automatic", "/ˌɔː.təˈmæt.ɪk/", "tự động", "With practice, speaking becomes more automatic.", "5.5+"),
            ],
        },
    },
    {
        "subtype": "Academic",
        "payload": {
            "title": "Why Bilingual Children Adapt Well",
            "passage": (
                "A. Half a century ago, many educators worried that raising children with two languages would confuse them and slow their school progress. Modern developmental psychology has completely overturned that view.\n\n"
                "B. While young bilingual children may initially have a slightly smaller vocabulary in each single language than monolingual peers, their combined vocabulary across both languages is usually equal or larger—and by primary school age, any gap disappears.\n\n"
                "C. Researchers have also observed social advantages. Because bilingual children must constantly judge which language each listener understands, they often develop strong perspective-taking skills—the ability to see a situation from another person's point of view—earlier than monolingual children.\n\n"
                "D. For families wishing to raise bilingual children, experts recommend consistency rather than perfection: speaking one language regularly at home and exposing children to books, songs and relatives who use it naturally."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Modern psychologists still believe bilingualism confuses young children.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "Modern developmental psychology has completely overturned that view", "explanation_vi": "Tâm lý học hiện đại đã bác bỏ hoàn toàn quan điểm cũ → FALSE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "By primary school age, vocabulary gaps in each language usually vanish.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "by primary school age, any gap disappears", "explanation_vi": "'vanish' = 'disappears'."},
                {"id": "3", "qtype": "Multiple Choice", "question": "Why do bilingual children often develop strong perspective-taking skills?", "options": ["A. They watch more TV", "B. They regularly consider which language a listener understands", "C. They attend private schools", "D. They read faster"], "correct_answer": "B. They regularly consider which language a listener understands", "evidence_quote": "constantly judge which language each listener understands", "explanation_vi": "Phải liên tục quan sát người đối diện hiểu ngôn ngữ nào."},
                {"id": "4", "qtype": "Multiple Choice", "question": "What do experts recommend to parents raising bilingual children?", "options": ["A. Strict grammar tests", "B. Consistency through daily home use, books and songs", "C. Waiting until age 12", "D. Avoiding relatives"], "correct_answer": "B. Consistency through daily home use, books and songs", "evidence_quote": "recommend consistency rather than perfection", "explanation_vi": "Ưu tiên sự đều đặn hơn là sự hoàn hảo."},
                {"id": "5", "qtype": "Short Answer", "question": "What word describes a person who speaks only one language? (ONE WORD)", "options": [], "correct_answer": "monolingual", "evidence_quote": "monolingual peers", "explanation_vi": "Đoạn B/C: 'monolingual'."},
                {"id": "6", "qtype": "Short Answer", "question": "What do experts recommend instead of perfection? (ONE WORD)", "options": [], "correct_answer": "consistency", "evidence_quote": "recommend consistency rather than perfection", "explanation_vi": "Đoạn D: 'consistency' (sự đều đặn)."},
            ],
            "key_vocab": [
                _v("overturn", "/ˌəʊ.vəˈtɜːn/", "lật ngược, bác bỏ", "New research overturned the old theory.", "7.0+"),
                _v("initially", "/ɪˈnɪʃ.əl.i/", "ban đầu", "Initially, speaking felt awkward.", "6.0+"),
                _v("perspective", "/pəˈspek.tɪv/", "góc nhìn", "Travel gives you a broader perspective.", "6.5+"),
                _v("consistency", "/kənˈsɪs.tən.si/", "sự đều đặn, kiên trì", "Consistency beats cramming in language study.", "6.5+"),
            ],
        },
    },
    {
        "subtype": "Academic",
        "payload": {
            "title": "How Architecture Shapes Mood",
            "passage": (
                "A. Most urban residents spend nearly 90 per cent of their lives indoors, yet we rarely notice how strongly room design affects our emotions and health. A growing field called environmental psychology studies exactly how buildings influence human behaviour.\n\n"
                "B. Natural daylight is one of the strongest factors. A landmark hospital study found that surgery patients placed in rooms with views of trees recovered faster and needed fewer painkillers than patients facing a brick wall. Similarly, offices with large windows report higher employee satisfaction and fewer headaches.\n\n"
                "C. Ceiling height and colours also play subtle roles. High ceilings tend to encourage freer, abstract thinking, whereas lower ceilings can help people focus on detailed work. Soft greens and warm wood tones generally lower heart rates compared with harsh fluorescent lighting and bare grey walls.\n\n"
                "D. Architects increasingly use \"biophilic design\"—bringing natural light, plants and organic textures inside schools, clinics and apartments—to create calmer, healthier spaces."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Most city residents spend almost 90 per cent of their time inside buildings.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "spend nearly 90 per cent of their lives indoors", "explanation_vi": "'almost' = 'nearly', 'inside buildings' = 'indoors'."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Patients with views of trees needed more painkillers.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "needed fewer painkillers", "explanation_vi": "Cần ÍT thuốc giảm đau hơn → FALSE."},
                {"id": "3", "qtype": "Multiple Choice", "question": "What kind of thinking do high ceilings tend to encourage?", "options": ["A. Abstract thinking", "B. Mathematical calculation", "C. Memorising dates", "D. Sleeping"], "correct_answer": "A. Abstract thinking", "evidence_quote": "High ceilings tend to encourage freer, abstract thinking", "explanation_vi": "Trần nhà cao khuyến khích tư duy trừu tượng, cởi mở."},
                {"id": "4", "qtype": "Multiple Choice", "question": "What is 'biophilic design'?", "options": ["A. Building taller skyscrapers", "B. Incorporating natural light, plants and organic textures indoors", "C. Using only grey concrete", "D. Removing windows"], "correct_answer": "B. Incorporating natural light, plants and organic textures indoors", "evidence_quote": "bringing natural light, plants and organic textures inside", "explanation_vi": "Đưa yếu tố thiên nhiên vào không gian trong nhà."},
                {"id": "5", "qtype": "Short Answer", "question": "What field studies how buildings affect human behaviour? (TWO WORDS)", "options": [], "correct_answer": "environmental psychology", "evidence_quote": "A growing field called environmental psychology", "explanation_vi": "Đoạn A: 'environmental psychology'."},
                {"id": "6", "qtype": "Short Answer", "question": "What did the slower-recovering hospital patients face? (TWO WORDS)", "options": [], "correct_answer": "brick wall / a brick wall", "evidence_quote": "facing a brick wall", "explanation_vi": "Đoạn B: 'brick wall'."},
            ],
            "key_vocab": [
                _v("landmark", "/ˈlænd.mɑːk/", "mang tính bước ngoặt", "It was a landmark medical study.", "7.0+"),
                _v("subtle", "/ˈsʌt.əl/", "tinh tế, khó nhận thấy ngay", "Lighting has a subtle effect on mood.", "6.5+"),
                _v("abstract", "/ˈæb.strækt/", "trừu tượng", "Part 3 asks more abstract questions.", "6.5+"),
                _v("satisfaction", "/ˌsæt.ɪsˈfæk.ʃən/", "sự hài lòng", "Job satisfaction matters as much as pay.", "6.0+"),
            ],
        },
    },
    {
        "subtype": "General Training",
        "payload": {
            "title": "Riverside Community Library — Membership Guide",
            "passage": (
                "Joining the library\n"
                "Membership is free for anyone who lives, works or studies in the Riverside area. Bring one form of photo ID and proof of address dated within the last three months. Children under 16 need a parent or guardian's signature.\n\n"
                "Borrowing\n"
                "Adult members may borrow up to 12 items at once. Books are loaned for three weeks and DVDs for one week. Items can be renewed up to three times unless another member has reserved them. Reservations cost 50p per item, except children's books which are free.\n\n"
                "Late returns\n"
                "There are no fines on children's items. Adult items incur 20p per day, up to a maximum of £5 per item. Members owing more than £10 cannot borrow further items until paid.\n\n"
                "Facilities & Hours\n"
                "Free Wi-Fi is available everywhere. Study rooms on the first floor hold up to six people. Printing costs 10p per black-and-white page and 40p per colour page.\n"
                "Monday–Friday: 9 a.m. – 8 p.m. | Saturday: 10 a.m. – 5 p.m. | Sunday: closed."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "You must live in the Riverside area to join the library.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "lives, works or studies in the Riverside area", "explanation_vi": "Làm việc hoặc học ở đó cũng được → FALSE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Reserving a children's book is free.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "except children's books which are free", "explanation_vi": "Sách thiếu nhi đặt trước miễn phí → TRUE."},
                {"id": "3", "qtype": "True/False/Not Given", "question": "The library is open on Sunday afternoons.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "Sunday: closed", "explanation_vi": "Chủ nhật đóng cửa → FALSE."},
                {"id": "4", "qtype": "Multiple Choice", "question": "What is the maximum late fee for one adult book?", "options": ["A. 20p", "B. £1", "C. £5", "D. £10"], "correct_answer": "C. £5", "evidence_quote": "up to a maximum of £5 per item", "explanation_vi": "£10 là mức nợ khóa quyền mượn, không phải mức phạt tối đa 1 cuốn."},
                {"id": "5", "qtype": "Short Answer", "question": "How long can DVDs be borrowed for? (TWO WORDS)", "options": [], "correct_answer": "one week / 1 week", "evidence_quote": "DVDs for one week", "explanation_vi": "1 tuần."},
                {"id": "6", "qtype": "Short Answer", "question": "How many people can use a first-floor study room? (A NUMBER)", "options": [], "correct_answer": "6 / six", "evidence_quote": "hold up to six people", "explanation_vi": "Tối đa 6 người."},
            ],
            "key_vocab": [
                _v("renew", "/rɪˈnjuː/", "gia hạn", "You can renew books online.", "5.5+"),
                _v("guardian", "/ˈɡɑː.di.ən/", "người giám hộ", "A guardian must sign the form.", "6.0+"),
                _v("incur", "/ɪnˈkɜːr/", "chịu (phí, phạt)", "Late payments incur a fee.", "6.5+"),
                _v("facilities", "/fəˈsɪl.ə.tiz/", "tiện ích, cơ sở vật chất", "The centre has modern facilities.", "5.5+"),
            ],
        },
    },
    {
        "subtype": "General Training",
        "payload": {
            "title": "Greenway Fitness Club — New Member Information",
            "passage": (
                "Welcome to Greenway Fitness!\n"
                "Opening Hours: Daily from 6:00 a.m. to 10:00 p.m., including public holidays (closing at 6:00 p.m. on Christmas Eve).\n\n"
                "Induction Session\n"
                "Before using the weight machines, all new members must attend a free 30-minute induction with a qualified trainer. Sessions run every hour on the hour and can be booked at reception or through our mobile app.\n\n"
                "Group Classes\n"
                "Yoga, spinning and swimming classes are included in Full Membership at no extra cost. Off-Peak members (entering between 9:30 a.m. and 4:00 p.m.) pay £4 per class. Please cancel bookings at least three hours in advance so waiting-list members can take your place.\n\n"
                "Lockers & Towels\n"
                "Lockers require a £1 coin, which is returned when you unlock the door. Clean towels can be hired at reception for £1.50. Please wipe down equipment after use."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "The gym stays open until 10:00 p.m. on Christmas Eve.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "closing at 6:00 p.m. on Christmas Eve", "explanation_vi": "Đêm Giáng sinh đóng cửa lúc 6 giờ tối → FALSE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "New members have to pay extra for their induction session.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "a free 30-minute induction", "explanation_vi": "Buổi hướng dẫn miễn phí → FALSE."},
                {"id": "3", "qtype": "Multiple Choice", "question": "How much does an Off-Peak member pay for a yoga class?", "options": ["A. Free", "B. £1.50", "C. £4", "D. £10"], "correct_answer": "C. £4", "evidence_quote": "Off-Peak members... pay £4 per class", "explanation_vi": "Thành viên ngoài giờ cao điểm trả £4 mỗi lớp."},
                {"id": "4", "qtype": "Multiple Choice", "question": "How far in advance should members cancel a class booking?", "options": ["A. 30 minutes", "B. 1 hour", "C. At least 3 hours", "D. 24 hours"], "correct_answer": "C. At least 3 hours", "evidence_quote": "at least three hours in advance", "explanation_vi": "Ít nhất 3 tiếng trước giờ học."},
                {"id": "5", "qtype": "Short Answer", "question": "What coin is needed to use a locker? (ONE NUMBER/CURRENCY)", "options": [], "correct_answer": "£1 / 1 pound / one pound", "evidence_quote": "Lockers require a £1 coin", "explanation_vi": "Đồng xu £1 (được hoàn lại)."},
                {"id": "6", "qtype": "Short Answer", "question": "How much does it cost to hire a towel?", "options": [], "correct_answer": "£1.50 / 1.50", "evidence_quote": "hired at reception for £1.50", "explanation_vi": "Thuê khăn hết £1.50."},
            ],
            "key_vocab": [
                _v("induction", "/ɪnˈdʌk.ʃən/", "buổi hướng dẫn nhập môn", "All new staff attend an induction.", "6.0+"),
                _v("off-peak", "/ˌɒfˈpiːk/", "ngoài giờ cao điểm", "Off-peak train tickets are cheaper.", "6.0+"),
                _v("in advance", "/ɪn ədˈvɑːns/", "trước (thời gian)", "Book your seat in advance.", "5.5+"),
                _v("hire", "/haɪər/", "thuê", "You can hire a bike near the beach.", "5.5+"),
            ],
        },
    },
    {
        "subtype": "General Training",
        "payload": {
            "title": "Westlake Trains — Refund & Delay Policy",
            "passage": (
                "Delayed Journeys\n"
                "If your train arrives at its destination 15 to 29 minutes late, you can claim a 25 per cent refund on the price of a single ticket. Delays of 30 to 59 minutes qualify for a 50 per cent refund, and delays of 60 minutes or more entitle you to a full 100 per cent refund.\n\n"
                "How to Claim\n"
                "Submit your claim online within 28 days of your travel date. You will need a clear photo of your paper ticket or your e-ticket reference number. Refunds are paid back to your original payment card within ten working days.\n\n"
                "Unused Tickets\n"
                "Standard Anytime and Off-Peak tickets that have not been used can be refunded minus a £5 administration fee. Advance tickets are non-refundable, although you may change the travel time before departure for a £10 fee plus any difference in fare."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "A 20-minute delay qualifies for a 50 per cent refund.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "15 to 29 minutes late... 25 per cent refund", "explanation_vi": "Trễ 20 phút chỉ được hoàn 25% → FALSE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Passengers have up to 28 days after travelling to request a delay refund.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "within 28 days of your travel date", "explanation_vi": "Trong vòng 28 ngày → TRUE."},
                {"id": "3", "qtype": "Multiple Choice", "question": "How long does it take to receive a refund to your payment card?", "options": ["A. Immediately", "B. Within 10 working days", "C. Within 28 days", "D. One month"], "correct_answer": "B. Within 10 working days", "evidence_quote": "within ten working days", "explanation_vi": "Trong vòng 10 ngày làm việc."},
                {"id": "4", "qtype": "Multiple Choice", "question": "What can you do with an Advance ticket if your plans change?", "options": ["A. Get a full refund", "B. Change the travel time before departure for £10 plus fare difference", "C. Give it to a friend for free", "D. Nothing at all"], "correct_answer": "B. Change the travel time before departure for £10 plus fare difference", "evidence_quote": "change the travel time before departure for a £10 fee plus any difference in fare", "explanation_vi": "Vé Advance không hoàn tiền nhưng được đổi giờ trước khi tàu chạy."},
                {"id": "5", "qtype": "Short Answer", "question": "How late must a train be for a 100 per cent refund? (NUMBER + WORD)", "options": [], "correct_answer": "60 minutes / one hour", "evidence_quote": "delays of 60 minutes or more", "explanation_vi": "Từ 60 phút trở lên."},
                {"id": "6", "qtype": "Short Answer", "question": "What is the administration fee for refunding an unused Standard ticket?", "options": [], "correct_answer": "£5 / 5 pounds", "evidence_quote": "minus a £5 administration fee", "explanation_vi": "Phí hành chính £5."},
            ],
            "key_vocab": [
                _v("entitle", "/ɪnˈtaɪ.təl/", "cho quyền hưởng", "This pass entitles you to free entry.", "6.5+"),
                _v("submit", "/səbˈmɪt/", "nộp", "Submit your form online.", "5.5+"),
                _v("non-refundable", "/ˌnɒn.rɪˈfʌn.də.bəl/", "không hoàn tiền", "Sale items are non-refundable.", "6.0+"),
                _v("departure", "/dɪˈpɑː.tʃər/", "giờ khởi hành", "Check the departure board.", "5.5+"),
            ],
        },
    },
    {
        "subtype": "General Training",
        "payload": {
            "title": "Office Guide — Working from Home Policy",
            "passage": (
                "Eligibility\n"
                "All permanent staff who have completed their three-month probation period may apply to work from home up to two days per week. Interns and temporary contractors are normally expected to work on site.\n\n"
                "Core Hours & Communication\n"
                "Remote staff must be available online during core hours (10:00 a.m. to 3:30 p.m.) and respond to team messages promptly. Any request to swap a remote day should be approved by your line manager at least 24 hours ahead.\n\n"
                "Equipment & Safety\n"
                "The company provides a laptop and headset. Employees may claim up to £150 once every two years towards an ergonomic chair or desk lamp by uploading receipts to the HR portal. Please ensure your home internet connection is password-protected and never share work devices with family members."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Brand-new employees can immediately work from home in their first month.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "completed their three-month probation period", "explanation_vi": "Phải qua 3 tháng thử việc mới được đăng ký → FALSE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Staff may claim £150 every year for home office equipment.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "once every two years", "explanation_vi": "2 năm một lần, không phải mỗi năm → FALSE."},
                {"id": "3", "qtype": "Multiple Choice", "question": "How many days per week can eligible staff work remotely?", "options": ["A. One day", "B. Up to two days", "C. Three days", "D. Five days"], "correct_answer": "B. Up to two days", "evidence_quote": "up to two days per week", "explanation_vi": "Tối đa 2 ngày mỗi tuần."},
                {"id": "4", "qtype": "Multiple Choice", "question": "Who must approve a request to change a remote day?", "options": ["A. The IT team", "B. Your line manager", "C. Reception", "D. Nobody"], "correct_answer": "B. Your line manager", "evidence_quote": "approved by your line manager at least 24 hours ahead", "explanation_vi": "Quản lý trực tiếp duyệt trước ít nhất 24 tiếng."},
                {"id": "5", "qtype": "Short Answer", "question": "What two items does the company provide? (laptop and ONE WORD)", "options": [], "correct_answer": "headset", "evidence_quote": "provides a laptop and headset", "explanation_vi": "Laptop và tai nghe ('headset')."},
                {"id": "6", "qtype": "Short Answer", "question": "Where should employees upload receipts to claim equipment costs? (TWO WORDS)", "options": [], "correct_answer": "HR portal", "evidence_quote": "uploading receipts to the HR portal", "explanation_vi": "Cổng nhân sự ('HR portal')."},
            ],
            "key_vocab": [
                _v("probation", "/prəˈbeɪ.ʃən/", "thời gian thử việc", "She passed her probation easily.", "6.0+"),
                _v("promptly", "/ˈprɒmpt.li/", "nhanh chóng, kịp thời", "Please reply to clients promptly.", "6.0+"),
                _v("eligible", "/ˈel.ɪ.dʒə.bəl/", "đủ điều kiện", "Students are eligible for a discount.", "6.5+"),
                _v("ergonomic", "/ˌɜː.ɡəˈnɒm.ɪk/", "công thái học (tốt cho tư thế)", "An ergonomic chair prevents back pain.", "6.5+"),
            ],
        },
    },
]


def build_reading_items() -> list[dict[str, Any]]:
    from app.bank_data.reading_endurance_bank import EXTENDED_READINGS

    items: list[dict[str, Any]] = []
    for idx, entry in enumerate(_READINGS, start=1):
        payload = dict(entry["payload"])
        words = len((payload.get("passage") or "").split())
        q_count = len(payload.get("questions") or [])
        payload.setdefault("level", "Level 1")
        payload.setdefault("level_label", f"Level 1 · Nền tảng (~{words} từ · {q_count} câu)")
        payload["word_count"] = words
        items.append(
            {
                "seed_key": f"r-{idx:02d}",
                "skill": "reading",
                "subtype": entry["subtype"],
                "payload": payload,
            }
        )

    for entry in EXTENDED_READINGS:
        payload = dict(entry["payload"])
        words = len((payload.get("passage") or "").split())
        q_count = len(payload.get("questions") or [])
        lvl = payload.get("level", "Level 2")
        tag = "Trung cấp" if lvl == "Level 2" else "Chuẩn thi IELTS"
        payload["word_count"] = words
        payload["level_label"] = f"{lvl} · {tag} (~{words} từ · {q_count} câu)"
        items.append(
            {
                "seed_key": entry["seed_key"],
                "skill": "reading",
                "subtype": entry["subtype"],
                "payload": payload,
            }
        )
    return items
