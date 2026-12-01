"""64 original IELTS Writing prompts: 42 Task 2 + 12 Task 1 Academic + 10 Task 1 General Training."""

from __future__ import annotations

from typing import Any

_T2_TIPS: dict[str, list[str]] = {
    "opinion": [
        "Mở bài: paraphrase đề + nêu rõ lập trường (strongly agree / partly agree / disagree).",
        "Thân bài 1: luận điểm mạnh nhất + giải thích nhân-quả + ví dụ thực tế.",
        "Thân bài 2: luận điểm thứ hai hoặc phản biện ý kiến đối lập.",
        "Kết bài: khẳng định lại lập trường bằng từ ngữ khác, không thêm ý mới.",
    ],
    "discussion": [
        "Mở bài: paraphrase cả hai quan điểm + nêu rõ quan điểm cá nhân của bạn.",
        "Thân bài 1: phân tích quan điểm 1 với lý do và ví dụ khách quan.",
        "Thân bài 2: phân tích quan điểm 2 và nêu lý do vì sao bạn nghiêng về phía này (hoặc phía kia).",
        "Kết bài: tóm tắt ngắn 2 phía + nhấn mạnh lại quan điểm của bạn.",
    ],
    "problem_solution": [
        "Mở bài: paraphrase thực trạng + nêu rõ bài sẽ trình bày nguyên nhân/vấn đề và giải pháp.",
        "Thân bài 1: 2 nguyên nhân hoặc hệ lụy chính, phát triển sâu từng ý.",
        "Thân bài 2: 2 giải pháp khả thi tương ứng (chính phủ, nhà trường, doanh nghiệp, cá nhân).",
        "Kết bài: tóm gọn nguyên nhân và giải pháp then chốt.",
    ],
    "adv_disadv": [
        "Mở bài: paraphrase xu hướng + trả lời trực tiếp mặt lợi hay mặt hại lớn hơn.",
        "Thân bài 1: 2 lợi ích nổi bật kèm giải thích rõ ràng.",
        "Thân bài 2: 2 bất lợi chính kèm ví dụ cụ thể.",
        "Kết bài: tổng kết và khẳng định lại cán cân lợi – hại.",
    ],
    "two_part": [
        "Mở bài: paraphrase chủ đề + trả lời súc tích cả hai câu hỏi của đề.",
        "Thân bài 1: trả lời trọn vẹn câu hỏi 1 với 2 ý chính + ví dụ.",
        "Thân bài 2: trả lời trọn vẹn câu hỏi 2 với lập luận rõ ràng.",
        "Kết bài: tóm tắt câu trả lời cho cả hai vế hỏi.",
    ],
}

_T2_VOCAB: dict[str, list[str]] = {
    "education": ["tuition fees", "equal access to education", "vocational training", "academic pressure", "critical thinking", "lifelong learning"],
    "technology": ["digital literacy", "excessive screen time", "automation", "cybersecurity", "social isolation", "a double-edged sword"],
    "environment": ["carbon footprint", "renewable energy", "environmental degradation", "single-use plastics", "sustainable development", "mitigate climate change"],
    "health": ["a sedentary lifestyle", "processed food", "preventive healthcare", "mental well-being", "obesity epidemic", "public health campaigns"],
    "work": ["work-life balance", "job satisfaction", "remote working", "career advancement", "burnout", "flexible working hours"],
    "cities": ["urban sprawl", "traffic congestion", "affordable housing", "public infrastructure", "overcrowding", "green spaces"],
    "crime": ["deter crime", "rehabilitation programmes", "repeat offenders", "harsher penalties", "law enforcement", "root causes of crime"],
    "media": ["sensationalism", "misinformation", "freedom of the press", "public opinion", "biased reporting", "fact-checking"],
    "tourism": ["mass tourism", "local economy", "cultural heritage", "overtourism", "authentic experiences", "eco-tourism"],
    "government": ["public spending", "allocate funds", "taxpayers' money", "government subsidies", "public services", "long-term investment"],
    "family": ["nuclear family", "extended family", "generation gap", "parental guidance", "family bonds", "childcare responsibilities"],
    "culture": ["cultural identity", "globalisation", "traditional customs", "cultural diversity", "preserve heritage", "linguistic diversity"],
    "science": ["space exploration", "scientific breakthroughs", "research funding", "ethical implications", "practical applications", "technological innovation"],
    "sport": ["professional athletes", "exorbitant salaries", "role models", "team spirit", "physical fitness", "grassroots sports"],
    "transport": ["public transport network", "private car ownership", "commuting time", "road safety", "carbon emissions", "electric vehicles"],
    "ageing": ["an ageing population", "retirement age", "pension system", "healthcare burden", "elderly care", "labour shortage"],
    "advertising": ["consumerism", "target audience", "persuasive techniques", "impulse buying", "brand loyalty", "misleading claims"],
    "economy": ["income inequality", "cost of living", "economic growth", "small businesses", "financial literacy", "disposable income"],
    "food": ["locally sourced produce", "food miles", "food security", "factory farming", "nutritional value", "plant-based diets"],
    "animals": ["endangered species", "wildlife conservation", "animal testing", "natural habitat", "biodiversity loss", "humane alternatives"],
}

_TASK2_LIST: list[tuple[str, str, str, str]] = [
    ("education", "opinion", "Free university education",
     "Some people believe that university education should be free for every student, regardless of their family income. To what extent do you agree or disagree?"),
    ("education", "discussion", "Practical skills vs academic subjects",
     "Some people believe that schools should teach practical skills such as cooking and managing money, while others think schools should focus on academic subjects. Discuss both views and give your own opinion."),
    ("education", "adv_disadv", "Online university degrees",
     "Many students now choose to study online rather than attend classes in person. Do the advantages of this trend outweigh the disadvantages?"),
    ("education", "opinion", "Compulsory foreign language at primary school",
     "All children should be required to learn a foreign language from the age of six. To what extent do you agree or disagree?"),
    ("education", "problem_solution", "Exam stress in teenagers",
     "High school students today face far more academic pressure than previous generations. What are the causes of this pressure, and what measures can reduce it?"),
    ("education", "discussion", "Gap year before university",
     "Some students take a year off to work or travel before starting university, while others go straight from school to higher education. Discuss both views and give your own opinion."),
    ("technology", "adv_disadv", "Children and smartphones",
     "More and more children are given their own smartphones at a young age. Do the advantages of this development outweigh the disadvantages?"),
    ("technology", "opinion", "Artificial intelligence and human jobs",
     "Some people fear that artificial intelligence will replace many human jobs in the near future. To what extent do you agree that this is a serious threat?"),
    ("technology", "two_part", "Cashless society",
     "In many countries, digital payments are rapidly replacing cash. Why is this happening? Is it a positive or negative development?"),
    ("technology", "opinion", "Social media and real-life friendships",
     "Social media has made people less connected in real life rather than more connected. To what extent do you agree or disagree?"),
    ("technology", "problem_solution", "Online privacy and data collection",
     "Personal data is increasingly collected by technology companies whenever people use the internet. What problems does this create, and how can users and governments address them?"),
    ("environment", "discussion", "Government vs individual responsibility",
     "Some people think that environmental problems should be solved by governments and large companies, while others believe that individuals must take responsibility. Discuss both views and give your own opinion."),
    ("environment", "two_part", "Rising plastic waste",
     "The amount of plastic waste produced worldwide is increasing every year. Why is this happening? What can be done to reduce it?"),
    ("environment", "opinion", "Higher fuel taxes to cut pollution",
     "The best way to reduce air pollution is to increase the price of petrol for private vehicles. To what extent do you agree or disagree?"),
    ("environment", "problem_solution", "Fast fashion and textile waste",
     "Cheap, disposable clothing has led to massive amounts of textile waste around the world. What are the causes of this trend, and what solutions can you suggest?"),
    ("health", "problem_solution", "Rising obesity rates",
     "In many countries, the number of people who are overweight is increasing rapidly. What are the causes of this problem, and what measures could be taken to solve it?"),
    ("health", "opinion", "Sugar tax on unhealthy drinks",
     "Governments should impose heavy taxes on sugary drinks and fast food to improve public health. To what extent do you agree or disagree?"),
    ("health", "discussion", "Prevention vs treatment funding",
     "Some people argue that healthcare budgets should focus mainly on preventing illness, while others think more money should go to treating sick patients. Discuss both views and give your own opinion."),
    ("work", "opinion", "The four-day working week",
     "Some people argue that a four-day working week would benefit both employees and employers. To what extent do you agree or disagree?"),
    ("work", "discussion", "Job security vs job satisfaction",
     "Some people think that job security is more important than job satisfaction, while others believe that enjoying your work matters most. Discuss both views and give your own opinion."),
    ("work", "adv_disadv", "Permanent remote working",
     "Many companies now allow employees to work from home permanently instead of commuting to an office. Do the advantages of this change outweigh the disadvantages?"),
    ("work", "two_part", "Changing careers frequently",
     "Today, fewer people stay in the same career for their whole working life. Why is this happening, and is it a positive or negative trend?"),
    ("cities", "problem_solution", "Unaffordable city housing",
     "Housing in many large cities has become too expensive for young people. Why is this happening, and what can be done to address the problem?"),
    ("cities", "discussion", "Living in apartments vs houses",
     "Some people prefer to live in high-rise city apartments, while others would rather live in houses in quieter suburbs. Discuss both views and give your own opinion."),
    ("cities", "opinion", "Preserving historic buildings vs modern development",
     "Old historic buildings in city centres should be knocked down and replaced with modern, energy-efficient offices and homes. To what extent do you agree or disagree?"),
    ("crime", "discussion", "Longer prison sentences vs rehabilitation",
     "Some people think that the best way to reduce crime is to give longer prison sentences. Others believe there are better alternative ways of reducing crime. Discuss both views and give your own opinion."),
    ("crime", "problem_solution", "Youth crime in urban areas",
     "In many parts of the world, crime committed by young people is becoming a major concern. What are the main causes, and how can society reduce youth crime?"),
    ("crime", "opinion", "CCTV cameras in public spaces",
     "Increasing the number of security cameras in public places improves safety and outweighs any concerns about personal privacy. To what extent do you agree or disagree?"),
    ("media", "two_part", "Declining trust in news",
     "Many people today no longer trust the information they read in newspapers or online. Why is this the case? What can be done to improve the situation?"),
    ("media", "opinion", "Influencers as role models",
     "Social media influencers have a more negative than positive impact on young people's values and lifestyles. To what extent do you agree or disagree?"),
    ("tourism", "adv_disadv", "International mass tourism",
     "International tourism has become a huge industry in many parts of the world. Do the advantages of international tourism outweigh the disadvantages?"),
    ("tourism", "problem_solution", "Overtourism in heritage cities",
     "Popular historic cities are suffering from overcrowding caused by millions of tourists each year. What problems does this create, and how can destinations manage tourism sustainably?"),
    ("government", "opinion", "Public spending on the arts",
     "Some people think that governments should spend money on public services rather than on the arts, such as music and painting. To what extent do you agree or disagree?"),
    ("government", "discussion", "Free public museums and galleries",
     "Some people believe that museums and art galleries should be free for everyone, while others argue that visitors should pay an entrance fee. Discuss both views and give your own opinion."),
    ("family", "two_part", "Grandparents providing childcare",
     "In many families, grandparents now take care of young children while the parents are at work. Why is this happening? Is it a positive or negative development?"),
    ("family", "two_part", "Starting families later in life",
     "In many countries, people are choosing to have children later in life than in the past. What are the reasons for this trend, and do the advantages outweigh the disadvantages?"),
    ("culture", "opinion", "Globalisation and disappearing languages",
     "As countries become more connected, minor languages and traditional cultures are disappearing. Should governments spend money to save minority languages?"),
    ("science", "discussion", "Space exploration vs Earth's problems",
     "Some people believe that space exploration is a waste of money and that funds should be spent on solving problems on Earth. Others think it is essential for the future. Discuss both views and give your own opinion."),
    ("sport", "opinion", "Professional athletes' salaries",
     "Professional athletes often earn far more money than people in other important professions, such as nurses and teachers. Is this justified? To what extent do you agree or disagree?"),
    ("transport", "problem_solution", "Urban traffic congestion",
     "Traffic congestion is becoming a serious problem in many cities around the world. What are the main causes, and what solutions can you suggest?"),
    ("ageing", "two_part", "An ageing population",
     "In many countries, the proportion of older people is steadily increasing. What problems does this cause for society? What solutions can you suggest?"),
    ("advertising", "opinion", "Banning advertisements aimed at children",
     "Advertising aimed at children should be banned completely. To what extent do you agree or disagree?"),
]

_T1_ACADEMIC_TIPS = [
    "Mở bài: paraphrase đề bằng từ đồng nghĩa (shows → illustrates / compares / outlines).",
    "Overview: tóm tắt 2 đặc điểm nổi bật nhất (xu hướng chung, cao nhất/thấp nhất) — KHÔNG ghi số liệu chi tiết.",
    "Thân bài 1 & 2: nhóm dữ liệu hợp lý, nêu số liệu chính xác kèm so sánh tăng/giảm, gấp đôi, chênh lệch.",
    "Tuyệt đối không nêu quan điểm cá nhân; kiểm tra đúng thì theo mốc năm trong bảng.",
]
_T1_ACADEMIC_VOCAB = ["rose steadily", "experienced a sharp decline", "peaked at", "accounted for", "remained relatively stable", "by contrast", "outnumbered", "a twofold increase"]

_TASK1_ACADEMIC: list[tuple[str, str]] = [
    ("Cinema visits by age group (2005–2025)",
     "The table below shows the percentage of people in one country who visited the cinema at least once a month, by age group, in 2005, 2015 and 2025.\n\n"
     "| Age group | 2005 | 2015 | 2025 |\n|-----------|------|------|------|\n| 15–24 | 62% | 55% | 41% |\n| 25–34 | 48% | 46% | 39% |\n| 35–49 | 30% | 33% | 35% |\n| 50+ | 12% | 18% | 27% |\n\n"
     "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."),
    ("Household energy sources (1990 vs 2020)",
     "The table below shows the proportion of household energy that came from different sources in one country in 1990 and 2020.\n\n"
     "| Energy source | 1990 | 2020 |\n|---------------|------|------|\n| Coal | 41% | 9% |\n| Natural gas | 32% | 38% |\n| Oil | 19% | 14% |\n| Solar & wind | 2% | 29% |\n| Other | 6% | 10% |\n\n"
     "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."),
    ("Weekly hours spent on activities by university students",
     "The table below shows the average number of hours per week that university students spent on four activities in 2010 and 2024.\n\n"
     "| Activity | 2010 | 2024 |\n|----------|------|------|\n| Self-study | 14 | 11 |\n| Part-time work | 8 | 13 |\n| Social media | 6 | 17 |\n| Sport and exercise | 5 | 4 |\n\n"
     "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."),
    ("City museum visitors by month (2019 vs 2024)",
     "The table below shows the number of visitors (in thousands) to a city museum in four selected months in 2019 and 2024.\n\n"
     "| Month | 2019 | 2024 |\n|-------|------|------|\n| January | 12 | 15 |\n| April | 18 | 26 |\n| July | 35 | 31 |\n| October | 20 | 28 |\n\n"
     "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."),
    ("Commuting modes in a European city (2000–2025)",
     "The table below shows the percentage of commuters using five modes of transport in a European city in 2000, 2012 and 2025.\n\n"
     "| Mode of transport | 2000 | 2012 | 2025 |\n|-------------------|------|------|------|\n| Private car | 54% | 44% | 31% |\n| Bus | 22% | 20% | 19% |\n| Metro / Train | 14% | 21% | 28% |\n| Bicycle | 6% | 10% | 16% |\n| Walking | 4% | 5% | 6% |\n\n"
     "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."),
    ("Average monthly household spending in two countries",
     "The table below compares the percentage of monthly household income spent on five categories in Country A and Country B in 2024.\n\n"
     "| Category | Country A | Country B |\n|----------|-----------|-----------|\n| Housing | 34% | 22% |\n| Food & groceries | 18% | 31% |\n| Transport | 15% | 12% |\n| Education & health | 14% | 21% |\n| Leisure & other | 19% | 14% |\n\n"
     "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."),
    ("Online vs in-store retail sales (2015–2025)",
     "The data below shows the share of total retail sales (in %) completed online across four product categories in 2015, 2020 and 2025.\n\n"
     "| Category | 2015 | 2020 | 2025 |\n|----------|------|------|------|\n| Books & media | 45% | 64% | 76% |\n| Electronics | 28% | 49% | 61% |\n| Clothing | 16% | 33% | 42% |\n| Groceries | 4% | 14% | 19% |\n\n"
     "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."),
    ("University graduates by field and gender (2024)",
     "The table below shows the number of male and female graduates (in thousands) across five university subjects in one country in 2024.\n\n"
     "| Subject | Female | Male |\n|---------|--------|------|\n| Healthcare & Medicine | 48 | 21 |\n| Business & Economics | 41 | 44 |\n| Engineering | 14 | 46 |\n| Computer Science | 16 | 39 |\n| Education & Arts | 52 | 19 |\n\n"
     "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."),
    ("Municipal waste management methods (2000–2024)",
     "The table below shows how municipal solid waste (in %) was handled in one country in 2000, 2012 and 2024.\n\n"
     "| Method | 2000 | 2012 | 2024 |\n|--------|------|------|------|\n| Landfill | 68% | 46% | 22% |\n| Recycling | 18% | 32% | 47% |\n| Composting | 5% | 10% | 16% |\n| Incineration (energy) | 9% | 12% | 15% |\n\n"
     "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."),
    ("International students by destination country (2010 vs 2024)",
     "The table below shows the number of international university students (in thousands) enrolled in five countries in 2010 and 2024.\n\n"
     "| Country | 2010 | 2024 |\n|---------|------|------|\n| Country A | 690 | 980 |\n| Country B | 410 | 640 |\n| Country C | 260 | 510 |\n| Country D | 220 | 390 |\n| Country E | 140 | 310 |\n\n"
     "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."),
    ("Water consumption by sector in three regions",
     "The table below compares the percentage of freshwater used by agriculture, industry and households in three regions.\n\n"
     "| Region | Agriculture | Industry | Domestic |\n|--------|-------------|----------|----------|\n| South Asia | 82% | 10% | 8% |\n| Western Europe | 24% | 55% | 21% |\n| North America | 39% | 47% | 14% |\n\n"
     "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."),
    ("Coffee production in four countries (2015–2025)",
     "The table below shows annual coffee production (in million 60-kg bags) in four countries in 2015, 2020 and 2025.\n\n"
     "| Country | 2015 | 2020 | 2025 |\n|---------|------|------|------|\n| Brazil | 50.2 | 63.4 | 66.8 |\n| Vietnam | 28.7 | 29.0 | 31.5 |\n| Colombia | 14.0 | 13.8 | 12.6 |\n| Ethiopia | 6.7 | 7.6 | 9.1 |\n\n"
     "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."),
]

_T1_GT_TIPS = [
    "Câu đầu tiên nêu rõ lý do viết thư (I am writing to...).",
    "Phát triển đủ cả 3 gạch đầu dòng của đề, mỗi gạch đầu dòng thành 1 đoạn ngắn mạch lạc.",
    "Chọn đúng giọng văn: Formal (Dear Sir or Madam / Yours faithfully) hoặc Informal (Dear + tên / Best wishes).",
    "Kiểm tra độ dài tối thiểu 150 từ và tránh lỗi chính tả, thì động từ.",
]
_T1_GT_VOCAB = ["I am writing to enquire about", "I would be grateful if", "I look forward to hearing from you", "unfortunately", "at your earliest convenience", "please do not hesitate to contact me"]

_TASK1_GT: list[tuple[str, str]] = [
    ("Complaint about a faulty kitchen appliance",
     "You recently bought a piece of equipment for your kitchen, but it did not work properly.\n\nWrite a letter to the shop manager. In your letter:\n- describe the problem with the equipment\n- explain what happened when you contacted the shop\n- say what you would like the manager to do\n\nBegin your letter as follows: Dear Sir or Madam,"),
    ("Inviting a friend to your new city",
     "You have recently moved to a new city and want a friend to come and visit you.\n\nWrite a letter to your friend. In your letter:\n- describe your new home and the neighbourhood\n- suggest a suitable time for the visit\n- explain what you could do together\n\nBegin your letter as follows: Dear ...,"),
    ("Requesting a week off work",
     "You need to take a week off work for an important family event.\n\nWrite a letter to your manager. In your letter:\n- explain why you need the time off\n- suggest how your tasks could be covered while you are away\n- say the exact dates you would like to take off\n\nBegin your letter as follows: Dear ...,"),
    ("Noise late at night from neighbours",
     "Your neighbours have been making a lot of noise late at night.\n\nWrite a letter to your neighbours. In your letter:\n- describe the noise and when it happens\n- explain how it is affecting you and your daily routine\n- suggest a practical solution\n\nBegin your letter as follows: Dear ...,"),
    ("Enquiring about an evening course",
     "You would like to join an evening course at a local college.\n\nWrite a letter to the college. In your letter:\n- say which course you are interested in and why\n- ask about the timetable and tuition fees\n- ask whether any previous experience is required\n\nBegin your letter as follows: Dear Sir or Madam,"),
    ("Thanking a host family abroad",
     "You have just returned from staying with a host family in another country.\n\nWrite a letter to the family. In your letter:\n- thank them warmly for their hospitality\n- describe what you enjoyed most during your stay\n- invite them to visit you in your home country\n\nBegin your letter as follows: Dear ...,"),
    ("Reporting a lost bag on a train",
     "You left a bag on a train during a recent journey.\n\nWrite a letter to the lost property office of the train company. In your letter:\n- give details of your journey (date, time, route)\n- describe the bag and its contents\n- explain how they can contact you and return the bag\n\nBegin your letter as follows: Dear Sir or Madam,"),
    ("Suggesting improvements to a local gym",
     "You are a member of a local sports centre, and you think some of its facilities could be improved.\n\nWrite a letter to the centre manager. In your letter:\n- explain what you currently like about the sports centre\n- describe two problems with the facilities or classes\n- suggest specific improvements\n\nBegin your letter as follows: Dear Sir or Madam,"),
    ("Apologising for missing a friend's party",
     "You were invited to a friend's birthday celebration, but an unexpected situation stopped you from attending.\n\nWrite a letter to your friend. In your letter:\n- apologise for missing the party\n- explain why you could not attend\n- suggest meeting up soon to celebrate together\n\nBegin your letter as follows: Dear ...,"),
    ("Applying for a weekend volunteer role",
     "A local animal rescue shelter is looking for weekend volunteers.\n\nWrite a letter to the volunteer coordinator. In your letter:\n- explain why you want to volunteer at the shelter\n- describe any relevant skills or experience you have\n- state when you are available to start\n\nBegin your letter as follows: Dear Sir or Madam,"),
]


def build_writing_items() -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for idx, (theme, etype, title, prompt) in enumerate(_TASK2_LIST, start=1):
        items.append({
            "seed_key": f"w2-{idx:02d}",
            "skill": "writing",
            "subtype": "Task 2",
            "payload": {
                "title": f"Task 2 — {title}",
                "task_type": "Task 2",
                "prompt": prompt,
                "min_words": 250,
                "time_minutes": 40,
                "outline_tips_vi": _T2_TIPS[etype],
                "useful_vocab": _T2_VOCAB[theme],
            },
        })
    for idx, (title, prompt) in enumerate(_TASK1_ACADEMIC, start=1):
        items.append({
            "seed_key": f"w1a-{idx:02d}",
            "skill": "writing",
            "subtype": "Task 1 Academic",
            "payload": {
                "title": f"Task 1 Academic — {title}",
                "task_type": "Task 1",
                "prompt": prompt,
                "min_words": 150,
                "time_minutes": 20,
                "outline_tips_vi": _T1_ACADEMIC_TIPS,
                "useful_vocab": _T1_ACADEMIC_VOCAB,
            },
        })
    for idx, (title, prompt) in enumerate(_TASK1_GT, start=1):
        items.append({
            "seed_key": f"w1g-{idx:02d}",
            "skill": "writing",
            "subtype": "Task 1 General Training",
            "payload": {
                "title": f"Task 1 Letter — {title}",
                "task_type": "Task 1",
                "prompt": prompt,
                "min_words": 150,
                "time_minutes": 20,
                "outline_tips_vi": _T1_GT_TIPS,
                "useful_vocab": _T1_GT_VOCAB,
            },
        })
    return items
