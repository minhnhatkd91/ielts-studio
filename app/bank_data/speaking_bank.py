"""84 original IELTS Speaking sets: 32 Part 1 + 32 Part 2 Cue Cards + 20 Part 3 Discussions."""

from __future__ import annotations

from typing import Any

_SP1_TIPS = [
    "Trả lời 2–4 câu cho mỗi câu hỏi: ý chính + lý do + ví dụ ngắn.",
    "Tránh trả lời cộc lốc Yes/No; dùng cụm dẫn tự nhiên (Well, Actually, To be honest).",
    "Chú ý chia đúng thì (quá khứ cho câu hỏi về tuổi thơ, hiện tại cho thói quen).",
]
_SP1_PHRASES = ["To be honest,", "I'd say that...", "It really depends on...", "I'm quite fond of...", "Not really, mainly because..."]

_SP2_TIPS = [
    "Trong 1 phút chuẩn bị, ghi nhanh từ khóa cho từng gạch đầu dòng + 2–3 từ vựng đắt giá.",
    "Nói liên tục 1.5–2 phút theo trình tự: giới thiệu → bối cảnh → chi tiết cụ thể → cảm xúc & lý do.",
    "Đừng bỏ qua gạch đầu dòng cuối ('explain why/how you felt') — đây là phần dễ ăn điểm nhất.",
]
_SP2_PHRASES = ["I'd like to talk about...", "What made it truly memorable was...", "Looking back on it,", "It left a lasting impression on me because...", "All in all,"]

_SP3_TIPS = [
    "Trả lời có cấu trúc như mini-essay: quan điểm → giải thích → ví dụ xã hội → hệ quả/so sánh.",
    "Nói ở góc nhìn rộng (xã hội, thế hệ, quốc gia) thay vì chỉ kể chuyện cá nhân.",
    "Sử dụng cụm từ suy luận, so sánh (On the one hand..., In the long run..., It could be argued that...).",
]
_SP3_PHRASES = ["It could be argued that...", "On the one hand... on the other hand...", "In the long run,", "A striking example of this is...", "That's a fascinating question; I suppose..."]

_SPEAKING_P1: list[tuple[str, list[str]]] = [
    ("Hometown", ["Where is your hometown?", "What do you like most about it?", "Has your hometown changed much in recent years?", "Would you like to live there in the future?"]),
    ("Work or studies", ["Do you work or are you a student?", "Why did you choose that job or subject?", "What do you find most challenging about it?", "What would you like to do in the future?"]),
    ("Reading", ["Do you enjoy reading?", "What kind of things do you usually read?", "Do you prefer printed books or e-books?", "Did you read a lot when you were a child?"]),
    ("Weather", ["What's the weather usually like where you live?", "What's your favourite kind of weather?", "Does the weather affect your mood?", "Do you check the weather forecast often?"]),
    ("Music", ["How often do you listen to music?", "What kind of music do you like?", "Have you ever learned to play a musical instrument?", "Do you prefer listening to music alone or with others?"]),
    ("Cooking", ["Do you like cooking?", "Who usually cooks in your family?", "What's a dish you can cook well?", "Do you think children should learn to cook at school?"]),
    ("Mobile phones", ["How often do you use your phone each day?", "What do you mainly use it for?", "Could you live without your phone for a week?", "Do you think people use their phones too much?"]),
    ("Public transport", ["What kinds of public transport are there where you live?", "How often do you use public transport?", "What could be improved about public transport in your city?", "Do you prefer travelling by bus or by train?"]),
    ("Weekends", ["What do you usually do at the weekend?", "Did you do anything special last weekend?", "Do you prefer relaxing or being busy at weekends?", "Are weekends different now compared to when you were a child?"]),
    ("Photography", ["Do you like taking photos?", "What do you usually take photos of?", "Do you prefer taking photos with a phone or a camera?", "Do you ever print your photos?"]),
    ("Coffee and tea", ["Do you prefer drinking coffee or tea?", "How often do you visit cafés?", "When you have guests at home, what drinks do you usually offer them?", "Did you drink tea or coffee when you were younger?"]),
    ("Morning routine", ["Are you a morning person?", "What is the first thing you usually do after waking up?", "Is your morning routine different at weekends?", "Would you like to change anything about your mornings?"]),
    ("Parks and gardens", ["Are there many parks near where you live?", "How often do you visit a park?", "What activities do people usually do in parks in your country?", "Why are green spaces important in cities?"]),
    ("Shopping", ["Do you enjoy going shopping?", "Do you prefer shopping online or in physical stores?", "What kinds of things do you buy most often?", "Have you ever bought something you later regretted?"]),
    ("Sports and exercise", ["Do you do any regular exercise?", "What sports are most popular in your country?", "Did you play sports at school?", "Do you prefer watching sports on TV or live in a stadium?"]),
    ("Films and cinema", ["How often do you watch films?", "What genres of films do you enjoy most?", "Do you prefer watching movies at home or at the cinema?", "Is there a film you have watched more than once?"]),
    ("Languages", ["Which languages can you speak?", "What do you find most difficult about learning English?", "Would you like to learn another language in the future?", "How do you usually practise new vocabulary?"]),
    ("Friends", ["Do you prefer having a few close friends or a large group of friends?", "How do you usually keep in touch with your friends?", "What qualities do you value most in a friend?", "Have you made any new friends recently?"]),
    ("Sleep", ["How many hours of sleep do you usually get?", "Do you ever take a nap during the afternoon?", "What helps you fall asleep more easily?", "Do you sleep better on weekdays or at weekends?"]),
    ("Gifts", ["Do you enjoy giving gifts to other people?", "How do you usually choose a gift for someone?", "What was the best gift you have ever received?", "On what occasions do people exchange gifts in your country?"]),
    ("Pets and animals", ["Do you have a pet, or would you like to have one?", "What pets are most common where you live?", "Did you have any pets when you were growing up?", "Do you enjoy visiting zoos or wildlife parks?"]),
    ("Accommodation", ["Do you live in a house or an apartment?", "Which room in your home do you spend the most time in?", "What would you like to change about your current home?", "What kind of home would you like to live in one day?"]),
    ("Handwriting and typing", ["Do you write more by hand or by typing nowadays?", "Do you think good handwriting is still important?", "When was the last time you wrote a letter or card by hand?", "Can you tell much about a person from their handwriting?"]),
    ("Shoes and clothes", ["Do you prefer comfortable clothes or fashionable clothes?", "How often do you buy new shoes?", "Have your clothing tastes changed over the past few years?", "Do people in your country wear traditional clothes on special occasions?"]),
    ("Snacks and street food", ["What snacks do you usually eat between meals?", "Is street food popular where you live?", "Do you prefer sweet or savoury snacks?", "Have your eating habits changed since you were a child?"]),
    ("Time management", ["Are you good at managing your time?", "Do you use a calendar or to-do list to organise your day?", "How do you feel when someone arrives late to meet you?", "When is it hardest for you to stay on schedule?"]),
    ("Holidays and festivals", ["What is your favourite public holiday in your country?", "How do people usually celebrate it?", "Do you prefer spending holidays at home or travelling away?", "Did you enjoy holidays more when you were a child?"]),
    ("Art and drawing", ["Did you enjoy drawing or painting at school?", "Have you ever visited an art gallery?", "Do you have any paintings or posters on the walls of your room?", "Would you like to learn an artistic skill in the future?"]),
    ("Science", ["Did you enjoy science lessons at school?", "How do you usually learn about new scientific discoveries?", "Which area of science interests you the most?", "Do you think everyone should learn basic science?"]),
    ("Concentrating", ["When do you find it easiest to concentrate?", "What things usually distract you when you are studying or working?", "Do you like listening to background music while concentrating?", "What helps you refocus when you feel tired?"]),
    ("Flowers and plants", ["Do you like having plants or flowers in your home?", "Have you ever tried growing your own plants?", "On what occasions do people give flowers in your country?", "Do any flowers have a special meaning in your culture?"]),
    ("History", ["Do you find history interesting?", "Have you ever visited a historical museum or monument?", "How did you learn about history when you were at school?", "Do you enjoy watching historical films or documentaries?"]),
]

_SPEAKING_P2: list[tuple[str, str, list[str]]] = [
    ("A teacher who influenced you", "Describe a teacher who has influenced you.",
     ["who this teacher was", "what subject he or she taught", "what this teacher was like", "and explain how this teacher influenced you"]),
    ("A place you want to return to", "Describe a place you have visited that you would like to go back to.",
     ["where it is", "when you went there", "what you did there", "and explain why you would like to return"]),
    ("A skill that took a long time to learn", "Describe a skill that took you a long time to learn.",
     ["what the skill is", "when and how you learned it", "why it took a long time", "and explain how you feel about this skill now"]),
    ("A time you helped someone", "Describe a time when you helped someone.",
     ["who you helped", "what the situation was", "how you helped this person", "and explain how you felt about it"]),
    ("A book or film that made you think", "Describe a book or film that made you think deeply.",
     ["what it was", "when you read or watched it", "what it was about", "and explain why it made you think"]),
    ("A useful piece of technology", "Describe a piece of technology that you find very useful.",
     ["what it is", "when you got it", "how often you use it", "and explain why it is so useful to you"]),
    ("A memorable journey", "Describe a journey that you remember well.",
     ["where you went", "how you travelled", "who you went with", "and explain why this journey was memorable"]),
    ("A person who is good at their job", "Describe a person you know who is very good at their job.",
     ["who this person is", "what job he or she does", "how you know this person", "and explain why you think this person is good at the job"]),
    ("An outdoor activity you enjoy", "Describe an outdoor activity that you enjoy doing.",
     ["what the activity is", "where and when you do it", "who you do it with", "and explain why you enjoy it"]),
    ("A difficult decision", "Describe a time when you had to make a difficult decision.",
     ["what the decision was", "when you made it", "what options you had", "and explain why it was difficult"]),
    ("A quiet place you like to visit", "Describe a quiet place you like to spend time in.",
     ["where it is", "how you found out about it", "what you usually do there", "and explain why you enjoy spending time in this place"]),
    ("A meal you really enjoyed", "Describe a special meal you had with friends or family.",
     ["where and when you had it", "who was with you", "what food you ate", "and explain why this meal was so enjoyable"]),
    ("A goal you achieved", "Describe an important goal that you set yourself and achieved.",
     ["what the goal was", "why it was important to you", "what steps you took to achieve it", "and explain how you felt when you succeeded"]),
    ("An interesting older person", "Describe an older person you admire.",
     ["who this person is", "how you know him or her", "what kind of life this person has had", "and explain why you admire this person"]),
    ("A piece of good advice", "Describe a piece of useful advice someone gave you.",
     ["who gave you the advice", "what the situation was", "what the advice was", "and explain how the advice helped you"]),
    ("A website or app you use often", "Describe a website or mobile app that you use regularly.",
     ["what it is", "how you discovered it", "what you use it for", "and explain why it is helpful to you"]),
    ("A traditional festival", "Describe a traditional festival or celebration in your country.",
     ["what the festival is", "when it takes place", "what people usually do during it", "and explain why it is important to people in your country"]),
    ("A time you were very busy", "Describe a period in your life when you were extremely busy.",
     ["when it happened", "why you were so busy", "how you managed your time", "and explain how you felt during and after that period"]),
    ("A small business you admire", "Describe a successful small business that you know about.",
     ["what the business is", "where it is located", "what products or services it offers", "and explain why you think it is successful"]),
    ("Something you bought and loved", "Describe an item you bought that you were very happy with.",
     ["what you bought", "where and when you bought it", "why you decided to buy it", "and explain why you were so pleased with it"]),
    ("A historical place in your country", "Describe an important historical site you have visited or would like to visit.",
     ["where it is", "what it looks like", "what historical events are connected to it", "and explain why it is worth visiting"]),
    ("A time you learned from a mistake", "Describe a mistake you made that taught you an important lesson.",
     ["what the mistake was", "when it happened", "how you fixed or dealt with it", "and explain what you learned from the experience"]),
    ("A sport you would like to try", "Describe a sport or physical activity you have never done but would like to try.",
     ["what the sport is", "where people usually do it", "what equipment or training is needed", "and explain why you want to try it"]),
    ("An interesting conversation", "Describe a memorable conversation you had with someone.",
     ["who you spoke with", "where the conversation took place", "what you talked about", "and explain why it was memorable"]),
    ("A city you would like to visit", "Describe a city in another country that you would like to visit.",
     ["which city it is", "how you learned about it", "what you would like to see and do there", "and explain why this city appeals to you"]),
    ("A creative person you admire", "Describe a creative person whose work you admire.",
     ["who this person is", "what kind of creative work he or she does", "how you first heard about this person", "and explain why you admire their work"]),
    ("A time the weather changed your plans", "Describe an occasion when bad weather forced you to change your plans.",
     ["when it happened", "what your original plan was", "what you did instead", "and explain how you felt about the change"]),
    ("A helpful neighbour or community member", "Describe a person in your neighbourhood or community who helps others.",
     ["who this person is", "what he or she does to help", "how often you see this person", "and explain why people appreciate them"]),
    ("A live event or performance", "Describe a concert, play or sporting event you attended.",
     ["what the event was", "where and when it took place", "who you went with", "and explain what made it enjoyable"]),
    ("A childhood toy or game", "Describe a toy or game you loved when you were a child.",
     ["what it was", "who gave it to you or taught it to you", "how you played with it", "and explain why it meant so much to you"]),
    ("A time you waited for something", "Describe a time when you had to wait a long time for something important.",
     ["what you were waiting for", "why you had to wait", "what you did while waiting", "and explain how you felt when it finally happened"]),
    ("An environmental problem in your area", "Describe an environmental issue in your city or country.",
     ["what the problem is", "what causes it", "how it affects local people", "and explain what could be done to improve it"]),
]

_SPEAKING_P3: list[tuple[str, list[str]]] = [
    ("Education and teachers", ["What qualities make a great teacher?", "Do you think teachers will ever be replaced by AI or online platforms?", "Should teachers be paid more than they are now? Why?"]),
    ("Technology and society", ["How has technology changed the way people communicate?", "Why do some older people find it harder to adopt new technology?", "What are the risks of society relying too heavily on digital systems?"]),
    ("Tourism and travel", ["Why do people like to travel to other countries?", "What negative effects can mass tourism have on local communities?", "How might international travel change over the next twenty years?"]),
    ("Work and modern careers", ["What factors do young people consider when choosing a career?", "Is it better to stay in one profession for life or switch careers?", "How has remote work changed employer-employee relationships?"]),
    ("Protecting the environment", ["What practical actions can individuals take to reduce pollution?", "Should governments make recycling legally mandatory?", "Who holds greater responsibility for climate change: consumers or corporations?"]),
    ("Reading and the media", ["Do people read less deeply now than in the past?", "How do news consumption habits differ between younger and older generations?", "Should platforms be legally responsible for stopping misinformation?"]),
    ("Cities and transport", ["What are the main advantages and drawbacks of living in megacities?", "How can governments persuade commuters to switch from cars to public transport?", "Will cities become greener or more crowded in the future?"]),
    ("Family and generations", ["How have family structures changed in your country over recent decades?", "What valuable skills can younger and older generations learn from each other?", "Should elderly care be the responsibility of families or the state?"]),
    ("Decision-making and leadership", ["Why do some people struggle to make major life decisions?", "Should children be encouraged to make their own decisions from an early age?", "What makes someone an effective leader during a crisis?"]),
    ("Health and modern lifestyles", ["Why are lifestyle-related diseases increasing despite better medicine?", "Should workplaces be responsible for supporting employees' mental health?", "How effective are government campaigns in changing unhealthy habits?"]),
    ("Culture and globalisation", ["Does globalisation threaten local traditions or help share them with the world?", "Why is it important to preserve historic buildings and museums?", "How does learning a foreign language change the way people view other cultures?"]),
    ("Shopping and consumerism", ["Why do people often buy more things than they actually need?", "How has e-commerce affected small local shops?", "Do you think consumers today care more about sustainability than price?"]),
    ("Success and ambition", ["How do different cultures define success?", "Is academic achievement a reliable predictor of success later in life?", "Can too much ambition ever have negative consequences?"]),
    ("Arts, music and creativity", ["Why should schools keep art and music in the curriculum?", "Should governments fund artists, or should art survive commercially?", "Can artificial intelligence truly be creative in the same way humans are?"]),
    ("Food and agriculture", ["How have people's eating habits changed over the past thirty years?", "Should schools provide free, healthy lunches for all children?", "What challenges will countries face in feeding growing populations?"]),
    ("Time and productivity", ["Why do many people feel busier today even though technology saves time?", "Is working longer hours always linked to higher productivity?", "How important is leisure time for a healthy society?"]),
    ("Advertising and persuasion", ["What techniques do advertisers use to influence consumer behaviour?", "Is online targeted advertising an invasion of privacy?", "Should there be stricter laws on promoting unhealthy products?"]),
    ("Sports and competition", ["What benefits do international sporting events bring to a host nation?", "Why is there such a large gap between the pay of top athletes and average workers?", "Does competitive sport build character or create unnecessary stress for children?"]),
    ("Science and innovation", ["Which scientific inventions of the past century have changed daily life the most?", "Should scientific research prioritise practical problems or pure curiosity?", "How can governments encourage more young people to study science?"]),
    ("Community and volunteering", ["Why do some people choose to do unpaid volunteer work?", "Do people today feel less connected to their neighbours than in the past?", "Should universities require students to complete community service before graduating?"]),
]


def build_speaking_items() -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for idx, (topic, questions) in enumerate(_SPEAKING_P1, start=1):
        items.append({
            "seed_key": f"s1-{idx:02d}",
            "skill": "speaking",
            "subtype": "Part 1",
            "payload": {
                "part": "Part 1",
                "topic": topic,
                "examiner_intro": f"Now, in this first part, I'd like to ask you some questions about {topic.lower()}.",
                "questions": questions,
                "cue_card_bullets": [],
                "prep_seconds": 0,
                "speak_seconds": 60,
                "tips_vi": _SP1_TIPS,
                "useful_phrases": _SP1_PHRASES,
            },
        })
    for idx, (topic, main_prompt, bullets) in enumerate(_SPEAKING_P2, start=1):
        items.append({
            "seed_key": f"s2-{idx:02d}",
            "skill": "speaking",
            "subtype": "Part 2",
            "payload": {
                "part": "Part 2",
                "topic": topic,
                "examiner_intro": "Now I'm going to give you a topic, and I'd like you to talk about it for one to two minutes. You have one minute to think about what you're going to say.",
                "questions": [main_prompt],
                "cue_card_bullets": bullets,
                "prep_seconds": 60,
                "speak_seconds": 120,
                "tips_vi": _SP2_TIPS,
                "useful_phrases": _SP2_PHRASES,
            },
        })
    for idx, (topic, questions) in enumerate(_SPEAKING_P3, start=1):
        items.append({
            "seed_key": f"s3-{idx:02d}",
            "skill": "speaking",
            "subtype": "Part 3",
            "payload": {
                "part": "Part 3",
                "topic": topic,
                "examiner_intro": f"Now I'd like to discuss some broader questions related to {topic.lower()}.",
                "questions": questions,
                "cue_card_bullets": [],
                "prep_seconds": 0,
                "speak_seconds": 90,
                "tips_vi": _SP3_TIPS,
                "useful_phrases": _SP3_PHRASES,
            },
        })
    return items
