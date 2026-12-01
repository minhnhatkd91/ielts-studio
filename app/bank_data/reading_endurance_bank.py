"""6 extended IELTS Reading passages (3 Level 2 ~420-480 words / 8 Qs + 3 Level 3 full-length ~700 words / 13 Qs)."""

from __future__ import annotations

from typing import Any

from app.bank_data import vocab as _v

_TFNG = ["TRUE", "FALSE", "NOT GIVEN"]

EXTENDED_READINGS: list[dict[str, Any]] = [
    # ===================== LEVEL 2 (Bridge: ~420-480 words, 8 Questions) =====================
    {
        "seed_key": "r-l2-01",
        "subtype": "Academic",
        "payload": {
            "level": "Level 2",
            "level_label": "Level 2 · Trung cấp (~440 từ · 8 câu)",
            "title": "How Public Libraries Reinvented Themselves in the Digital Age",
            "passage": (
                "A. Twenty years ago, many commentators predicted that smartphones, e-books and search engines would make public libraries obsolete. "
                "Why would anyone walk to a building to borrow a printed book when millions of articles could be downloaded in seconds? "
                "Yet statistics from Europe, North America and parts of Asia tell a different story. While traditional paper-book lending declined modestly in some towns, "
                "overall visits to modernised public libraries have remained surprisingly strong—and in several cities have actually risen since 2015.\n\n"
                "B. The secret behind this resilience is that libraries stopped defining themselves solely as warehouses for paper. "
                "Today, many branches operate as community learning hubs. Helsinki's central library, Oodi, which opened in 2018, is a widely cited model: "
                "less than a third of its floor space is taken up by bookshelves. The remaining space houses recording studios, sewing machines, 3D printers, quiet study rooms and play areas for young children. "
                "Residents do not pay a membership fee to enter; they simply reserve equipment using a free library card. "
                "Across Britain, Canada and Australia, smaller municipal libraries have adopted scaled-down versions of the same idea, offering tool-lending shelves, seed libraries for home gardeners, language-conversation circles for new migrants and free weekly coding clubs for teenagers who want practical digital skills outside school.\n\n"
                "C. Libraries have also become vital bridges across the digital divide. Even in wealthy countries, a significant minority of older adults and low-income families lack fast home internet or a reliable laptop. "
                "Public library computers allow job seekers to write applications, students to complete online homework, and elderly citizens to access healthcare portals with help from trained librarians. "
                "In addition, staff increasingly guide visitors through everyday digital hurdles—from renewing passports online to spotting deceptive scam messages. "
                "During periods of severe winter cold or summer heatwaves, city councils increasingly designate libraries as public 'warm spaces' or 'cooling centres' where anyone can sit comfortably without having to buy a coffee.\n\n"
                "D. Still, keeping these expanded services alive is far from easy. Local governments face tight budgets, and building maintenance, software licences and digital e-book fees cost far more than many taxpayers realise. "
                "In fact, publishers often charge libraries three to four times the retail price for an e-book licence that expires after a set number of loans. "
                "Librarians warn that without predictable long-term funding, smaller rural branches may be forced to cut evening hours or close altogether, leaving the very communities that rely on them most with fewer options."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Twenty years ago, most experts believed libraries would become more popular because of smartphones.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "many commentators predicted that smartphones, e-books and search engines would make public libraries obsolete", "explanation_vi": "Họ dự đoán thư viện sẽ lỗi thời ('obsolete'), trái ngược câu hỏi → FALSE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "In some cities, the total number of visits to updated libraries has increased since 2015.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "in several cities have actually risen since 2015", "explanation_vi": "Khớp trực tiếp đoạn A ('risen' = increased)."},
                {"id": "3", "qtype": "True/False/Not Given", "question": "More than half of Helsinki's Oodi library is filled with bookshelves.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "less than a third of its floor space is taken up by bookshelves", "explanation_vi": "Ít hơn 1/3 (<33%), không phải hơn một nửa → FALSE."},
                {"id": "4", "qtype": "True/False/Not Given", "question": "Oodi library is currently the largest library building in Northern Europe.", "options": _TFNG, "correct_answer": "NOT GIVEN", "evidence_quote": "Helsinki's central library, Oodi, which opened in 2018", "explanation_vi": "Bài không so sánh quy mô của Oodi với các thư viện khác ở Bắc Âu → NOT GIVEN."},
                {"id": "5", "qtype": "Multiple Choice", "question": "According to paragraph C, why are libraries called 'cooling centres' during heatwaves?", "options": ["A. They sell cold drinks cheaply", "B. Anyone can stay cool there without spending money", "C. They offer free swimming passes", "D. Only elderly people may enter"], "correct_answer": "B. Anyone can stay cool there without spending money", "evidence_quote": "where anyone can sit comfortably without having to buy a coffee", "explanation_vi": "Đoạn C: ai cũng có thể ngồi thoải mái mà không cần mua cà phê."},
                {"id": "6", "qtype": "Multiple Choice", "question": "What financial challenge regarding e-books is mentioned in paragraph D?", "options": ["A. Readers refuse to borrow e-books", "B. Publishers charge libraries much higher prices for expiring licences", "C. E-books cannot be read on library computers", "D. Staff do not know how to download them"], "correct_answer": "B. Publishers charge libraries much higher prices for expiring licences", "evidence_quote": "charge libraries three to four times the retail price for an e-book licence that expires", "explanation_vi": "Nhà xuất bản tính giá gấp 3–4 lần giá bán lẻ cho bản quyền có thời hạn."},
                {"id": "7", "qtype": "Short Answer", "question": "In what year did Helsinki's Oodi library open? (A NUMBER)", "options": [], "correct_answer": "2018", "evidence_quote": "opened in 2018", "explanation_vi": "Đoạn B: mở cửa năm 2018."},
                {"id": "8", "qtype": "Short Answer", "question": "What may smaller rural branches have to cut if funding is unstable? (TWO WORDS)", "options": [], "correct_answer": "evening hours", "evidence_quote": "forced to cut evening hours", "explanation_vi": "Đoạn D: 'cut evening hours'."},
            ],
            "key_vocab": [
                _v("obsolete", "/ˌɒb.səlˈiːt/", "lỗi thời, không còn dùng", "VHS tapes are now obsolete.", "6.5+"),
                _v("resilience", "/rɪˈzɪl.jəns/", "khả năng thích nghi, bền bỉ", "Small shops showed great resilience.", "6.5+"),
                _v("digital divide", "/ˈdɪdʒ.ɪ.təl dɪˈvaɪd/", "khoảng cách số (tiếp cận công nghệ)", "Free Wi-Fi helps narrow the digital divide.", "6.0+"),
                _v("designate", "/ˈdez.ɪɡ.neɪt/", "chỉ định, phân công", "The hall was designated as a shelter.", "6.5+"),
            ],
        },
    },
    {
        "seed_key": "r-l2-02",
        "subtype": "Academic",
        "payload": {
            "level": "Level 2",
            "level_label": "Level 2 · Trung cấp (~450 từ · 8 câu)",
            "title": "The Hidden Cost of Fast Fashion",
            "passage": (
                "A. Over the past two decades, the global clothing industry has undergone a dramatic acceleration. "
                "Whereas traditional retailers once released two or four seasonal collections each year, modern fast-fashion brands can design, manufacture and ship new styles to stores in less than three weeks. "
                "Lower retail prices have made trendy outfits accessible to millions of shoppers, and the average consumer today buys roughly sixty per cent more garments per year than someone in the year 2000.\n\n"
                "B. However, clothes are not only bought more frequently; they are also kept for half as long. "
                "Online shopping apps, influencer videos and constant flash sales encourage impulse purchases that may be worn only three or four times before falling out of favour. "
                "To keep costs low, many manufacturers rely heavily on polyester, a synthetic fibre made from petroleum. "
                "Polyester is cheap and resists wrinkling, but every time a synthetic garment is washed, thousands of microscopic plastic fibres break off and enter wastewater systems. "
                "Because standard water-treatment plants cannot trap all of these microfibres, significant amounts eventually reach rivers and oceans, where they are eaten by marine wildlife and gradually move up the food chain.\n\n"
                "C. Natural fabrics bring their own environmental pressures. Cotton requires vast quantities of freshwater and agricultural land: "
                "producing a single cotton T-shirt takes around 2,700 litres of water—roughly what one adult drinks over two and a half years. "
                "In addition, chemical dyes used to colour fabrics can pollute local waterways in manufacturing regions when factory regulations are weakly enforced, harming both farmland and drinking supplies. "
                "Once garments are discarded, the vast majority end up in landfills or incinerators; currently, less than one per cent of old clothing worldwide is recycled into new textile fibres, largely because blended fabrics like cotton-polyester are expensive to separate chemically.\n\n"
                "D. In response, both regulators and consumers are pushing for change. The European Union has proposed stricter rules requiring brands to pay for the collection and sorting of textile waste and to publish durability ratings on labels. "
                "Meanwhile, resale apps, clothing-rental services and community repair cafés are growing rapidly among younger buyers. "
                "Sustainability researchers emphasise that the greenest garment is almost always the one already hanging in a person's wardrobe: simply wearing an item for nine extra months can cut its carbon and water footprint by up to thirty per cent."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Fast-fashion companies can move a new clothing design into shops in under three weeks.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "ship new styles to stores in less than three weeks", "explanation_vi": "'less than three weeks' = under three weeks → TRUE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Consumers today keep each item of clothing longer than shoppers did in 2000.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "they are also kept for half as long", "explanation_vi": "Chỉ giữ lâu bằng một nửa trước kia → FALSE."},
                {"id": "3", "qtype": "True/False/Not Given", "question": "Water-treatment plants currently filter out 100% of synthetic microfibres.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "cannot trap all of these microfibres", "explanation_vi": "Không thể giữ lại toàn bộ vi sợi nhựa → FALSE."},
                {"id": "4", "qtype": "True/False/Not Given", "question": "Clothing-rental services are more profitable than fast-fashion brands.", "options": _TFNG, "correct_answer": "NOT GIVEN", "evidence_quote": "clothing-rental services and community repair cafés are growing rapidly", "explanation_vi": "Bài chỉ nói đang tăng trưởng nhanh, không so sánh lợi nhuận → NOT GIVEN."},
                {"id": "5", "qtype": "Multiple Choice", "question": "What raw material is polyester made from?", "options": ["A. Recycled cotton", "B. Petroleum", "C. Wood pulp", "D. Wool"], "correct_answer": "B. Petroleum", "evidence_quote": "a synthetic fibre made from petroleum", "explanation_vi": "Đoạn B nêu rõ polyester làm từ dầu mỏ ('petroleum')."},
                {"id": "6", "qtype": "Multiple Choice", "question": "What share of discarded clothing globally is currently recycled into new fibres?", "options": ["A. Less than 1%", "B. About 15%", "C. Nearly 30%", "D. Over 60%"], "correct_answer": "A. Less than 1%", "evidence_quote": "less than one per cent of old clothing worldwide is recycled into new textile fibres", "explanation_vi": "Đoạn C: ít hơn 1%."},
                {"id": "7", "qtype": "Short Answer", "question": "Approximately how many litres of water are needed to make one cotton T-shirt? (A NUMBER)", "options": [], "correct_answer": "2,700 / 2700", "evidence_quote": "takes around 2,700 litres of water", "explanation_vi": "Đoạn C: 2,700 lít nước."},
                {"id": "8", "qtype": "Short Answer", "question": "Wearing a garment for how many extra months can cut its footprint by up to 30%? (A NUMBER)", "options": [], "correct_answer": "9 / nine", "evidence_quote": "wearing an item for nine extra months", "explanation_vi": "Đoạn D: mặc thêm 9 tháng ('nine extra months')."},
            ],
            "key_vocab": [
                _v("garment", "/ˈɡɑː.mənt/", "món quần áo", "Each garment carries a care label.", "6.0+"),
                _v("synthetic", "/sɪnˈθet.ɪk/", "nhân tạo, tổng hợp", "Polyester is a synthetic material.", "6.0+"),
                _v("discard", "/dɪˈskɑːd/", "vứt bỏ", "Millions of tonnes of clothes are discarded.", "6.5+"),
                _v("durability", "/ˌdjʊə.rəˈbɪl.ə.ti/", "độ bền", "Consumers value comfort and durability.", "6.5+"),
            ],
        },
    },
    {
        "seed_key": "r-l2-03",
        "subtype": "Academic",
        "payload": {
            "level": "Level 2",
            "level_label": "Level 2 · Trung cấp (~450 từ · 8 câu)",
            "title": "Why Some Cities Are Removing Urban Highways",
            "passage": (
                "A. During the 1950s and 1960s, urban planners across the globe viewed multi-lane elevated highways as symbols of progress. "
                "Vast concrete expressways were carved straight through historic city centres and along waterfronts so suburban drivers could reach downtown offices quickly. "
                "Although these roads initially shaved minutes off morning commutes, they also cut residential districts in half, filled neighbouring streets with exhaust noise, and blocked residents from rivers and harbours. "
                "Decades later, however, many of those structures are nearing the end of their engineering lifespan, and cities face a choice: spend billions repairing ageing concrete or tear the highways down altogether.\n\n"
                "B. One of the most famous examples of highway removal occurred in Seoul, South Korea. "
                "In 2003, city leaders demolished a 5.8-kilometre elevated expressway that carried more than 160,000 vehicles daily over the buried Cheonggyecheon stream. "
                "Critics initially warned that removing such a busy road would trigger permanent gridlock across the capital, and thousands of local shopkeepers protested out of fear of losing passing customers. "
                "Yet city officials paired the demolition with major upgrades to bus lanes and metro connections. Instead of collapsing, overall traffic flowed smoothly as tens of thousands of drivers switched to public transport or altered their routes—a pattern urban economists describe as 'traffic evaporation'.\n\n"
                "C. The environmental and economic payoffs surprised even supporters. "
                "With the concrete overpass gone and the stream restored as a public park, summer air temperatures along the corridor dropped by more than three degrees Celsius compared with nearby streets, and fine-particle air pollution fell significantly. "
                "Birds, fish and native insects gradually returned to the clear water channel in the middle of a metropolis of ten million people. "
                "Small shops and cafés along the new waterfront park attracted millions of pedestrians each year, boosting nearby property values and tourism revenue.\n\n"
                "D. Similar projects have since been completed in San Francisco, Utrecht and Milwaukee, though transport researchers caution that highway removal is not a magic formula. "
                "Replacing a highway with parks or boulevards works smoothly only when residents have reliable public transit alternatives; without fast trains or buses, traffic simply spills onto narrow residential side streets. "
                "Furthermore, rising property values around newly beautified parks can price out long-term low-income tenants unless city councils protect affordable housing in advance."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "In the 1950s and 1960s, elevated city highways were widely seen as signs of modern progress.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "viewed multi-lane elevated highways as symbols of progress", "explanation_vi": "Khớp trực tiếp đoạn A."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Demolishing the Cheonggyecheon expressway in Seoul caused permanent traffic collapse.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "Instead of collapsing, overall traffic flowed smoothly", "explanation_vi": "Giao thông không bị tê liệt mà lưu thông ổn định nhờ nâng cấp xe buýt & metro → FALSE."},
                {"id": "3", "qtype": "True/False/Not Given", "question": "Summer air temperatures along the restored Cheonggyecheon stream fell by over 3°C.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "summer air temperatures along the corridor dropped by more than three degrees Celsius", "explanation_vi": "Đúng với đoạn C."},
                {"id": "4", "qtype": "True/False/Not Given", "question": "Utrecht spent more money on highway removal than San Francisco did.", "options": _TFNG, "correct_answer": "NOT GIVEN", "evidence_quote": "completed in San Francisco, Utrecht and Milwaukee", "explanation_vi": "Bài không hề so sánh chi phí giữa Utrecht và San Francisco → NOT GIVEN."},
                {"id": "5", "qtype": "Multiple Choice", "question": "How did Seoul prevent severe congestion after tearing down the expressway?", "options": ["A. By banning private cars completely", "B. By upgrading bus lanes and metro links at the same time", "C. By building a wider underground tunnel", "D. By doubling fuel taxes"], "correct_answer": "B. By upgrading bus lanes and metro links at the same time", "evidence_quote": "paired the demolition with major upgrades to bus lanes and metro connections", "explanation_vi": "Đoạn B: kết hợp phá dỡ với nâng cấp làn xe buýt và tàu điện ngầm."},
                {"id": "6", "qtype": "Multiple Choice", "question": "What social risk of highway-to-park projects is highlighted in paragraph D?", "options": ["A. Fewer tourists visit downtown", "B. Higher housing costs may push out low-income residents", "C. Parks require too many trees", "D. Buses become too slow"], "correct_answer": "B. Higher housing costs may push out low-income residents", "evidence_quote": "rising property values... can price out long-term low-income tenants", "explanation_vi": "Giá bất động sản tăng có thể đẩy người thuê thu nhập thấp rời đi."},
                {"id": "7", "qtype": "Short Answer", "question": "How long was the elevated expressway demolished in Seoul? (NUMBER + UNIT)", "options": [], "correct_answer": "5.8 kilometres / 5.8 km / 5.8-kilometre", "evidence_quote": "a 5.8-kilometre elevated expressway", "explanation_vi": "Đoạn B: 5.8 km."},
                {"id": "8", "qtype": "Short Answer", "question": "Without good transit, traffic may spill onto which streets? (TWO WORDS)", "options": [], "correct_answer": "side streets / residential streets", "evidence_quote": "spills onto narrow residential side streets", "explanation_vi": "Đoạn D: 'side streets' / 'residential streets'."},
            ],
            "key_vocab": [
                _v("demolish", "/dɪˈmɒl.ɪʃ/", "phá dỡ (công trình)", "The old bridge was demolished in 2010.", "6.0+"),
                _v("gridlock", "/ˈɡrɪd.lɒk/", "tắc nghẽn giao thông hoàn toàn", "Heavy snow led to citywide gridlock.", "6.5+"),
                _v("pedestrian", "/pəˈdes.tri.ən/", "người đi bộ", "The square is closed to cars for pedestrians.", "6.0+"),
                _v("tenant", "/ˈten.ənt/", "người thuê nhà", "New rules protect low-income tenants.", "6.0+"),
            ],
        },
    },

    # ===================== LEVEL 3 (Full Exam Endurance: ~680-780 words, 13 Questions) =====================
    {
        "seed_key": "r-l3-01",
        "subtype": "Academic",
        "payload": {
            "level": "Level 3",
            "level_label": "Level 3 · Chuẩn thi IELTS (~710 từ · 13 câu)",
            "title": "The Science of Bilingual Brains",
            "passage": (
                "A. For much of the early twentieth century, educators and psychologists in Western countries viewed raising children with two languages as a handicap. "
                "Early studies conducted in the 1920s compared immigrant children from poor backgrounds with wealthier monolingual peers and wrongly blamed bilingualism for lower school scores. "
                "Parents were frequently advised to abandon their heritage language at home so their children would not become 'mentally confused'. "
                "That assumption remained influential until 1962, when researchers Elizabeth Peal and Wallace Lambert tested French-English bilingual and monolingual ten-year-olds in Montreal who shared similar family incomes. "
                "Their findings overturned decades of prejudice: the bilingual children outperformed monolinguals on both verbal and non-verbal reasoning tasks.\n\n"
                "B. Modern brain-imaging technology has helped explain why managing two languages reshapes cognitive habits. "
                "When a bilingual speaker reads a word or prepares to speak in English, their second language does not simply switch off. "
                "Instead, both linguistic systems remain active at the same time in the brain. "
                "To pick the right word without accidentally mixing languages, the speaker relies continuously on the brain's executive control network—the same region responsible for focusing attention, filtering out distractions and switching smoothly between competing tasks. "
                "Every ordinary conversation, from ordering coffee to answering a colleague at work, therefore acts as a quiet mental gym that exercises attention control hundreds of times a day without conscious effort. "
                "Over years of daily switching, researchers have observed structural changes in white-matter tracts connecting frontal and language-processing areas.\n\n"
                "C. In young children, this constant mental workout can create temporary differences in vocabulary measurement. "
                "If a four-year-old bilingual child is tested in only one language, their word count in that single language may look slightly smaller than that of a monolingual child. "
                "However, when linguists count concepts known across both languages combined, bilingual children typically match or exceed monolinguals. "
                "Furthermore, research led by developmental psychologist Ellen Bialystok indicates that bilingual children often become aware earlier than monolinguals that words are arbitrary symbols—for instance, understanding that the same animal can be called 'dog' or 'chien' without changing what the animal is.\n\n"
                "D. For adults who learn a second language later in life, the rewards are somewhat different but still substantial. "
                "Adult learners rarely achieve a native-like accent as effortlessly as young children, largely because the brain's auditory system specialises in native speech sounds during infancy. "
                "Yet adults possess stronger analytical skills and existing grammar knowledge, which allows them to master reading comprehension and academic vocabulary faster than children in the early stages of formal study. "
                "Neuroimaging scans of university students taking intensive language courses have revealed measurable thickening in the hippocampus, an area vital for forming new memories, after just three months of dedicated study.\n\n"
                "E. Perhaps the most striking research concerns ageing brains. "
                "Clinical records from memory clinics in Toronto, Hyderabad and Edinburgh have shown that lifelong bilingual patients tend to develop noticeable symptoms of dementia four to five years later, on average, than monolingual patients with comparable education and health profiles. "
                "Crucially, bilingualism does not prevent physical brain damage from occurring. Rather, scientists describe the effect as 'cognitive reserve': a lifetime of switching between languages builds denser neural pathways that help the brain compensate and keep functioning normally for longer despite age-related decline.\n\n"
                "F. Not every psychologist accepts the boldest claims about a universal 'bilingual advantage', however. "
                "Since 2015, several large-scale replication studies have failed to detect a strong gap between healthy young bilingual and monolingual adults on laboratory attention tests. "
                "Critics argue that young adults are already operating at peak mental speed, leaving little room for extra gains to appear, and that earlier small studies may have been published more readily when they reported positive results. "
                "Even sceptical researchers agree, nonetheless, that speaking more than one language brings undeniable practical, cultural and career benefits—and carries zero evidence of the mental harm feared a century ago."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "In the 1920s, some studies unfairly blamed bilingualism for poor academic performance.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "wrongly blamed bilingualism for lower school scores", "explanation_vi": "Đoạn A nói rõ các nghiên cứu thập niên 1920 đã đổ lỗi sai cho việc song ngữ → TRUE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Peal and Lambert's 1962 Montreal study compared children from very different income levels.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "who shared similar family incomes", "explanation_vi": "Họ so sánh trẻ có mức thu nhập gia đình tương đồng ('similar'), trái ngược 'very different' → FALSE."},
                {"id": "3", "qtype": "True/False/Not Given", "question": "When a bilingual person speaks one language, the other language completely shuts down in the brain.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "both linguistic systems remain active at the same time", "explanation_vi": "Cả hai hệ thống ngôn ngữ đều hoạt động cùng lúc → FALSE."},
                {"id": "4", "qtype": "True/False/Not Given", "question": "Bilingual children always learn to read earlier than monolingual children.", "options": _TFNG, "correct_answer": "NOT GIVEN", "evidence_quote": "bilingual children often become aware earlier than monolinguals that words are arbitrary symbols", "explanation_vi": "Bài chỉ nói nhận thức ký hiệu sớm hơn, không hề nói học đọc sớm hơn → NOT GIVEN."},
                {"id": "5", "qtype": "True/False/Not Given", "question": "Lifelong bilingualism completely stops physical ageing damage in the brain.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "bilingualism does not prevent physical brain damage from occurring", "explanation_vi": "Đoạn E nêu rõ nó không ngăn tổn thương vật lý mà giúp bù trừ nhờ 'cognitive reserve' → FALSE."},
                {"id": "6", "qtype": "True/False/Not Given", "question": "Since 2015, some large studies have questioned whether young bilingual adults show superior attention test scores.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "failed to detect a strong gap between healthy young bilingual and monolingual adults", "explanation_vi": "Khớp hoàn toàn với đoạn F → TRUE."},
                {"id": "7", "qtype": "Multiple Choice", "question": "What does paragraph C say about testing a young bilingual child's vocabulary in only one language?", "options": ["A. It always proves bilingualism slows speech", "B. It can make their vocabulary look slightly smaller than it truly is overall", "C. It shows they forget their home language", "D. It is the most accurate method"], "correct_answer": "B. It can make their vocabulary look slightly smaller than it truly is overall", "evidence_quote": "word count in that single language may look slightly smaller... when linguists count concepts known across both languages combined, bilingual children typically match or exceed", "explanation_vi": "Đo 1 ngôn ngữ riêng lẻ sẽ thấy ít hơn một chút, nhưng tính tổng cả 2 ngôn ngữ thì bằng hoặc hơn."},
                {"id": "8", "qtype": "Multiple Choice", "question": "According to paragraph D, what advantage do adult language learners have over young children?", "options": ["A. Effortless native accents", "B. Faster mastery of reading and academic vocabulary early on", "C. Larger social circles", "D. Less need for memory"], "correct_answer": "B. Faster mastery of reading and academic vocabulary early on", "evidence_quote": "allows them to master reading comprehension and academic vocabulary faster than children", "explanation_vi": "Người lớn có tư duy phân tích và nền ngữ pháp sẵn nên học đọc hiểu & từ học thuật nhanh hơn ở giai đoạn đầu."},
                {"id": "9", "qtype": "Multiple Choice", "question": "Why do critics in paragraph F think young bilingual adults rarely outperform peers on lab attention tests?", "options": ["A. They stop using their second language at university", "B. Young adults are already near peak mental speed", "C. Laboratory tests are written only in English", "D. They feel nervous during scans"], "correct_answer": "B. Young adults are already near peak mental speed", "evidence_quote": "young adults are already operating at peak mental speed, leaving little room for extra gains", "explanation_vi": "Đoạn F nêu rõ thanh niên đang ở đỉnh tốc độ trí óc nên khó thấy chênh lệch rõ."},
                {"id": "10", "qtype": "Short Answer", "question": "Which brain network helps bilinguals pick the right word and filter distractions? (TWO WORDS)", "options": [], "correct_answer": "executive control / executive network", "evidence_quote": "the brain's executive control network", "explanation_vi": "Đoạn B: 'executive control' (network)."},
                {"id": "11", "qtype": "Short Answer", "question": "Which memory-related brain area thickened in university students after three months of intensive language study? (ONE WORD)", "options": [], "correct_answer": "hippocampus", "evidence_quote": "measurable thickening in the hippocampus", "explanation_vi": "Đoạn D: 'hippocampus' (hồi hải mã)."},
                {"id": "12", "qtype": "Short Answer", "question": "On average, how many years later do lifelong bilinguals show dementia symptoms? (TWO NUMBERS)", "options": [], "correct_answer": "four to five / 4 to 5 / 4-5", "evidence_quote": "four to five years later, on average", "explanation_vi": "Đoạn E: 'four to five' (4–5 năm)."},
                {"id": "13", "qtype": "Short Answer", "question": "What two-word term do scientists use to describe the brain's backup pathways that compensate for ageing? (TWO WORDS)", "options": [], "correct_answer": "cognitive reserve", "evidence_quote": "describe the effect as 'cognitive reserve'", "explanation_vi": "Đoạn E: 'cognitive reserve'."},
            ],
            "key_vocab": [
                _v("handicap", "/ˈhæn.dɪ.kæp/", "bất lợi, trở ngại", "Lack of funding was a serious handicap.", "6.5+"),
                _v("outperform", "/ˌaʊt.pəˈfɔːm/", "vượt trội hơn về thành tích", "The new model outperformed earlier versions.", "6.5+"),
                _v("arbitrary", "/ˈɑː.bɪ.trər.i/", "mang tính quy ước / tùy ý", "Words are arbitrary symbols for objects.", "7.0+"),
                _v("compensate", "/ˈkɒm.pən.seɪt/", "bù đắp, bù trừ", "Strong pathways compensate for ageing.", "6.5+"),
            ],
        },
    },
    {
        "seed_key": "r-l3-02",
        "subtype": "Academic",
        "payload": {
            "level": "Level 3",
            "level_label": "Level 3 · Chuẩn thi IELTS (~720 từ · 13 câu)",
            "title": "Cooling Cities Without Air Conditioning",
            "passage": (
                "A. Across the world, cities are heating up faster than the rural regions that surround them. "
                "Dark asphalt roads, concrete office towers and heat-trapping roofs absorb solar radiation throughout the day and release it slowly after sunset—a phenomenon known as the urban heat island effect. "
                "As a result, downtown neighbourhoods can be between three and seven degrees Celsius warmer at night than nearby farmland. "
                "The standard modern response has been to install more air conditioners, yet mechanical cooling carries a painful paradox: "
                "every unit pumps hot exhaust air directly onto the street while consuming vast quantities of electricity, raising peak energy demand and warming the city even further.\n\n"
                "B. Long before electricity existed, architects in hot climates developed passive cooling techniques that worked with local wind and sunlight rather than fighting them. "
                "In central Iran, builders constructed tall masonry towers called badgirs—or windcatchers—above traditional courtyard houses. "
                "These towers capture cooler breezes several metres above street level and channel them downward into living rooms, often passing the airflow over an underground water canal so evaporation lowers the indoor temperature by up to ten degrees. "
                "Similarly, historic towns in southern Spain and Greece rely on narrow, shaded alleys and thick whitewashed walls that reflect sunlight instead of absorbing it.\n\n"
                "C. Modern urban planners are now adapting these centuries-old principles alongside new materials. "
                "One of the simplest interventions is painting dark flat roofs with highly reflective white coatings, often called 'cool roofs'. "
                "In Ahmedabad, India—a city where summer temperatures regularly exceed 45 degrees Celsius—municipal teams and community groups coated thousands of tin and concrete roofs in low-income districts with solar-reflective paint and lime wash. "
                "Measurements showed that indoor room temperatures inside treated homes dropped by two to five degrees Celsius, noticeably reducing heat-related hospital visits at a fraction of the cost of air conditioning. "
                "Because standard dark bitumen roofs absorb up to ninety per cent of incoming sunlight, a reflective topcoat dramatically cuts the heat travelling through ceilings into upper-floor rooms. "
                "Local painters and women's cooperatives were trained to apply the coatings before each hot season, turning climate adaptation into a source of community employment as well as public health protection.\n\n"
                "D. Vegetation provides an equally powerful natural cooling engine. "
                "Trees not only cast direct shade over pavements and bus stops, but also release moisture through their leaves in a process called evapotranspiration, which cools the surrounding air. "
                "In Medellin, Colombia, city officials converted thirty major roads and waterways into interconnected 'green corridors' planted with hundreds of thousands of native trees and shrubs. "
                "Within three years of planting, surface temperatures along those routes fell by roughly two degrees Celsius, while cyclists and pedestrians returned to streets that had previously felt unbearably hot. "
                "Replacing sealed concrete car parks with permeable grass tiles and neighbourhood pocket parks further lowers stored ground heat while helping avenues absorb heavy summer storms.\n\n"
                "E. Water features and building orientation also matter greatly in dense modern skylines. "
                "Because tall glass skyscrapers can block natural sea breezes from reaching inland neighbourhoods, cities such as Singapore and Hong Kong now enforce strict 'wind corridor' guidelines. "
                "Before approving a high-rise development, urban authorities run computer simulations to verify that new towers leave open gaps aligned with prevailing coastal winds. "
                "In Paris, engineers are expanding a massive district-cooling network that uses chilled water from the River Seine to cool museums, hospitals and office blocks through insulated underground pipes, using roughly half as much electricity as conventional individual chillers.\n\n"
                "F. Experts stress that no single measure can protect every city from rising global temperatures. "
                "Cool roofs lose effectiveness if dust accumulates and is never cleaned; trees require drought-tolerant species and regular maintenance so they survive dry summers; and underground cooling pipes demand high upfront investment. "
                "Even so, combining reflective surfaces, shaded walkways, airflow planning and targeted green spaces offers a proven path toward liveable cities that stay cool without overloading power grids."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "At night, city centres can be several degrees warmer than nearby countryside.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "downtown neighbourhoods can be between three and seven degrees Celsius warmer at night than nearby farmland", "explanation_vi": "Khớp trực tiếp đoạn A (nóng hơn 3–7°C về đêm)."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "Air conditioners help lower outdoor street temperatures when running at full power.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "every unit pumps hot exhaust air directly onto the street... warming the city even further", "explanation_vi": "Máy lạnh xả khí nóng trực tiếp ra đường làm phố nóng thêm → FALSE."},
                {"id": "3", "qtype": "True/False/Not Given", "question": "Iranian windcatchers needed small electric fans to push cool air indoors.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "Long before electricity existed... capture cooler breezes... channel them downward", "explanation_vi": "Xây từ rất lâu trước khi có điện và dùng gió tự nhiên → FALSE."},
                {"id": "4", "qtype": "True/False/Not Given", "question": "In Ahmedabad, reflective roof paint lowered indoor temperatures by up to five degrees.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "indoor room temperatures inside treated homes dropped by two to five degrees Celsius", "explanation_vi": "Đoạn C xác nhận giảm 2–5°C → TRUE."},
                {"id": "5", "qtype": "True/False/Not Given", "question": "Medellin's green corridors were funded mainly by private car companies.", "options": _TFNG, "correct_answer": "NOT GIVEN", "evidence_quote": "city officials converted thirty major roads and waterways", "explanation_vi": "Không nhắc gì tới nguồn tài trợ từ hãng xe → NOT GIVEN."},
                {"id": "6", "qtype": "True/False/Not Given", "question": "Paris's river-based cooling pipes use about half the electricity of standard individual units.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "using roughly half as much electricity as conventional individual chillers", "explanation_vi": "Khớp chính xác đoạn E → TRUE."},
                {"id": "7", "qtype": "Multiple Choice", "question": "Why did traditional towns in Greece and Spain use whitewashed walls?", "options": ["A. White paint was the cheapest dye", "B. Light surfaces reflect sunlight instead of absorbing heat", "C. They made streets easier to see at night", "D. They kept insects away"], "correct_answer": "B. Light surfaces reflect sunlight instead of absorbing heat", "evidence_quote": "thick whitewashed walls that reflect sunlight instead of absorbing it", "explanation_vi": "Đoạn B: tường quét vôi trắng phản xạ ánh nắng thay vì hấp thụ nhiệt."},
                {"id": "8", "qtype": "Multiple Choice", "question": "How does vegetation cool air beyond simply casting shade?", "options": ["A. By absorbing car exhaust", "B. By releasing moisture through leaves", "C. By blocking coastal winds", "D. By reflecting street lights"], "correct_answer": "B. By releasing moisture through leaves", "evidence_quote": "release moisture through their leaves in a process called evapotranspiration", "explanation_vi": "Đoạn D: quá trình thoát hơi nước qua lá ('evapotranspiration')."},
                {"id": "9", "qtype": "Multiple Choice", "question": "What do Singapore and Hong Kong check before approving tall buildings?", "options": ["A. Whether all roofs are painted lime white", "B. Whether towers leave open gaps for coastal breezes", "C. Whether rivers flow underneath", "D. Whether offices ban air conditioners"], "correct_answer": "B. Whether towers leave open gaps for coastal breezes", "evidence_quote": "verify that new towers leave open gaps aligned with prevailing coastal winds", "explanation_vi": "Đoạn E: mô phỏng máy tính đảm bảo hành lang gió biển."},
                {"id": "10", "qtype": "Short Answer", "question": "What is the traditional Iranian word for a cooling windcatcher tower? (ONE WORD)", "options": [], "correct_answer": "badgirs / badgir", "evidence_quote": "tall masonry towers called badgirs", "explanation_vi": "Đoạn B: 'badgirs'."},
                {"id": "11", "qtype": "Short Answer", "question": "How many major roads and waterways did Medellin turn into green corridors? (A NUMBER)", "options": [], "correct_answer": "30 / thirty", "evidence_quote": "converted thirty major roads and waterways", "explanation_vi": "Đoạn D: 30 tuyến ('thirty')."},
                {"id": "12", "qtype": "Short Answer", "question": "Which river supplies chilled water for Paris's underground district-cooling network? (TWO WORDS)", "options": [], "correct_answer": "River Seine / the Seine / Seine", "evidence_quote": "chilled water from the River Seine", "explanation_vi": "Đoạn E: 'River Seine'."},
                {"id": "13", "qtype": "Short Answer", "question": "What can reduce the effectiveness of cool roofs if it is never cleaned off? (ONE WORD)", "options": [], "correct_answer": "dust", "evidence_quote": "lose effectiveness if dust accumulates", "explanation_vi": "Đoạn F: bụi bám ('dust')."},
            ],
            "key_vocab": [
                _v("paradox", "/ˈpær.ə.dɒks/", "nghịch lý", "Air cooling creates an energy paradox.", "6.5+"),
                _v("evaporation", "/ɪˌvæp.əˈreɪ.ʃən/", "sự bay hơi", "Evaporation cools the passing breeze.", "6.0+"),
                _v("corridor", "/ˈkɒr.ɪ.dɔːr/", "hành lang, tuyến nối", "Green corridors cooled the city roads.", "6.0+"),
                _v("upfront", "/ˌʌpˈfrʌnt/", "trả trước, ban đầu", "Solar panels have high upfront costs.", "6.5+"),
            ],
        },
    },
    {
        "seed_key": "r-l3-03",
        "subtype": "Academic",
        "payload": {
            "level": "Level 3",
            "level_label": "Level 3 · Chuẩn thi IELTS (~710 từ · 13 câu)",
            "title": "The Rise, Fall and Return of Night Trains",
            "passage": (
                "A. For nearly a century after the first sleeping carriages rolled across Europe and North America in the 1860s, overnight trains represented the height of long-distance travel. "
                "Passengers boarded in the evening, dined in wood-panelled restaurant cars, slept in private berths and stepped out in another capital city refreshed for morning meetings. "
                "By the late 1990s, however, that golden age seemed finished. Two rival forces squeezed sleeper trains from opposite sides: "
                "daytime high-speed rail slashed five-hour journeys to two hours, while budget airlines began selling cross-border flights for less than the price of a train ticket.\n\n"
                "B. Facing mounting financial losses, several national railway operators quietly dismantled their overnight networks. "
                "Germany's Deutsche Bahn shut down its entire sleeper division in 2016, arguing that maintaining specialised carriages used only once per night could never compete with low-cost jets. "
                "France and Spain followed similar paths, cutting all but a handful of domestic overnight lines. "
                "Yet one smaller state operator chose a bold gamble in the opposite direction: Austria's federal railway, ÖBB, bought dozens of Germany's unwanted sleeper carriages and launched a unified brand called Nightjet.\n\n"
                "C. Timing proved to be ÖBB's greatest ally. Within a few years, public awareness of aviation's climate footprint surged across Europe—especially in Sweden, where the word 'flygskam' (flight shame) entered everyday conversation. "
                "Younger professionals and environmentally conscious families began weighing carbon emissions alongside price when planning cross-border trips. "
                "Studies by the European Environment Agency estimate that an overnight rail journey emits roughly ten to twenty times less carbon dioxide per passenger than a short-haul flight covering the same route. "
                "For business travellers and holidaymakers alike, boarding in Vienna at nine in the evening and arriving in central Paris or Amsterdam before breakfast suddenly felt both practical and responsible, sparing passengers a night in an expensive hotel as well as early-morning airport taxi rides.\n\n"
                "D. Passenger demand soon outstripped available beds, prompting governments and private start-ups to revive sleeper routes from Brussels to Prague and from Paris to Berlin. "
                "During peak summer and ski seasons, tickets on popular Nightjet corridors frequently sell out months in advance. "
                "To attract modern travellers who dislike cramped six-berth compartments, ÖBB unveiled next-generation trains featuring compact solo 'mini-cabins'—capsule-style pods with sliding privacy doors, reading lamps, folding breakfast tables and wireless phone chargers. "
                "For families and couples, upgraded deluxe rooms now include private showers and toilets, removing one of the main complaints about older overnight carriages, while dedicated storage bays accommodate bicycles, pushchairs and winter sports gear.\n\n"
                "E. Despite strong passenger enthusiasm, running profitable night trains remains remarkably complicated. "
                "Unlike budget airlines that fly a single plane four or five times a day, a sleeper train can make only one trip every twenty-four hours while carrying far fewer passengers per carriage than a seated commuter train. "
                "Crossing national borders creates further technical headaches: European countries still use different electrical voltages, signalling systems and safety rules, meaning locomotives often have to be swapped at border stations in the middle of the night. "
                "Track-access charges—fees railways pay to use rails—are also much heavier than the fuel taxes paid by airlines, because international aviation kerosene remains largely tax-exempt.\n\n"
                "F. Transport economists therefore argue that night trains will not replace airlines overnight, nor do they need to. "
                "Their sweet spot lies in routes between 700 and 1,500 kilometres, where daytime rail takes too long but flying involves tedious airport security queues and long transfers into city centres. "
                "If governments level the playing field through fairer track fees, coordinated timetable slots and simpler cross-border ticket booking on a single platform, overnight rail could once again become a dependable backbone of low-carbon travel. "
                "Several European ministries have already begun joint procurement talks so smaller operators can lease modern sleeping carriages rather than financing entire fleets alone, lowering the financial barrier that once killed overnight rail across the continent."
            ),
            "questions": [
                {"id": "1", "qtype": "True/False/Not Given", "question": "Overnight trains lost passengers in the late 1990s partly because of daytime high-speed rail and budget flights.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "daytime high-speed rail... while budget airlines began selling cross-border flights", "explanation_vi": "Đoạn A chỉ ra đúng 2 đối thủ kẹp từ hai phía → TRUE."},
                {"id": "2", "qtype": "True/False/Not Given", "question": "In 2016, Germany's Deutsche Bahn expanded its overnight sleeper network.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "shut down its entire sleeper division in 2016", "explanation_vi": "Họ đóng cửa toàn bộ mảng tàu ngủ năm 2016, không phải mở rộng → FALSE."},
                {"id": "3", "qtype": "True/False/Not Given", "question": "Austria's ÖBB purchased unwanted sleeper carriages from Germany.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "bought dozens of Germany's unwanted sleeper carriages", "explanation_vi": "Khớp trực tiếp đoạn B → TRUE."},
                {"id": "4", "qtype": "True/False/Not Given", "question": "An overnight train produces roughly ten to twenty times less CO2 per passenger than an equivalent short flight.", "options": _TFNG, "correct_answer": "TRUE", "evidence_quote": "emits roughly ten to twenty times less carbon dioxide per passenger than a short-haul flight", "explanation_vi": "Khớp chính xác đoạn C → TRUE."},
                {"id": "5", "qtype": "True/False/Not Given", "question": "Nightjet's new mini-cabins are cheaper than seats on budget airlines.", "options": _TFNG, "correct_answer": "NOT GIVEN", "evidence_quote": "compact solo 'mini-cabins'—capsule-style pods", "explanation_vi": "Đoạn D mô tả tiện nghi mini-cabin nhưng không so sánh giá với vé máy bay giá rẻ → NOT GIVEN."},
                {"id": "6", "qtype": "True/False/Not Given", "question": "European countries all share the exact same railway electrical voltage and signalling system.", "options": _TFNG, "correct_answer": "FALSE", "evidence_quote": "still use different electrical voltages, signalling systems and safety rules", "explanation_vi": "Các nước châu Âu vẫn dùng điện áp & tín hiệu khác nhau → FALSE."},
                {"id": "7", "qtype": "Multiple Choice", "question": "Why did ÖBB introduce solo 'mini-cabins' on its newer sleeper trains?", "options": ["A. To double the speed of the trains", "B. To appeal to travellers who want more privacy than shared six-berth rooms", "C. Because families refused to buy tickets", "D. To save electricity"], "correct_answer": "B. To appeal to travellers who want more privacy than shared six-berth rooms", "evidence_quote": "attract modern travellers who dislike cramped six-berth compartments... sliding privacy doors", "explanation_vi": "Đoạn D: thu hút khách hiện đại không thích phòng ghép 6 giường chật chội."},
                {"id": "8", "qtype": "Multiple Choice", "question": "According to paragraph E, why do sleeper trains struggle financially compared with budget planes?", "options": ["A. Planes make several trips daily, while sleeper trains run only once every 24 hours", "B. Train drivers refuse to work at night", "C. Passengers never buy breakfast on board", "D. Railways do not pay track fees"], "correct_answer": "A. Planes make several trips daily, while sleeper trains run only once every 24 hours", "evidence_quote": "fly a single plane four or five times a day, a sleeper train can make only one trip every twenty-four hours", "explanation_vi": "Hiệu suất quay vòng thấp (1 chuyến/ngày) và ít khách hơn tàu ngồi."},
                {"id": "9", "qtype": "Multiple Choice", "question": "What distance range do economists consider the ideal 'sweet spot' for night trains?", "options": ["A. Under 300 km", "B. Between 700 and 1,500 km", "C. Over 3,000 km", "D. Exactly 500 km"], "correct_answer": "B. Between 700 and 1,500 km", "evidence_quote": "routes between 700 and 1,500 kilometres", "explanation_vi": "Đoạn F: 700 đến 1.500 km."},
                {"id": "10", "qtype": "Short Answer", "question": "What brand name did Austria's ÖBB give to its overnight train service? (ONE WORD)", "options": [], "correct_answer": "Nightjet", "evidence_quote": "launched a unified brand called Nightjet", "explanation_vi": "Đoạn B: 'Nightjet'."},
                {"id": "11", "qtype": "Short Answer", "question": "Which country popularised the term 'flygskam' (flight shame)? (ONE WORD)", "options": [], "correct_answer": "Sweden", "evidence_quote": "especially in Sweden, where the word 'flygskam'", "explanation_vi": "Đoạn C: Thụy Điển ('Sweden')."},
                {"id": "12", "qtype": "Short Answer", "question": "What often has to be changed at border stations in the middle of the night? (ONE WORD)", "options": [], "correct_answer": "locomotives", "evidence_quote": "locomotives often have to be swapped at border stations", "explanation_vi": "Đoạn E: đầu máy tàu ('locomotives')."},
                {"id": "13", "qtype": "Short Answer", "question": "What airline fuel remains largely free from tax? (ONE OR TWO WORDS)", "options": [], "correct_answer": "aviation kerosene / kerosene", "evidence_quote": "international aviation kerosene remains largely tax-exempt", "explanation_vi": "Đoạn E: 'aviation kerosene' / 'kerosene'."},
            ],
            "key_vocab": [
                _v("dismantle", "/dɪsˈmæn.təl/", "giải thể, tháo dỡ", "Several operators dismantled their night routes.", "6.5+"),
                _v("outstrip", "/ˌaʊtˈstrɪp/", "vượt xa (cung vượt cầu)", "Passenger demand soon outstripped available seats.", "7.0+"),
                _v("cramped", "/kræmpt/", "chật chội", "Travelers disliked cramped compartments.", "6.0+"),
                _v("tax-exempt", "/ˌtæks.ɪɡˈzempt/", "được miễn thuế", "International aviation fuel is largely tax-exempt.", "6.5+"),
            ],
        },
    },
]
