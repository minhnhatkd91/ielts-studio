"""Original entry passages and additional sections of the early classroom papers."""

ENTRY_READING = """On the first Saturday in April, Minh carried a broken desk lamp to West Street Library. He usually went there to borrow books. That morning, however, a sign beside the door said, 'Repair morning: bring one small object and learn how to fix it.' He had bought a new bulb, but the lamp still did not work. He hoped someone would repair it while he went shopping.

Inside, a volunteer named Ruth handed him a pencil and a card. He had to describe the problem and write down one thing he had already tried. Then she asked him to sit beside her. The volunteers did not take objects away to repair them in private. Their aim was to teach visitors a skill they could use again. Before they looked at the lamp together, Ruth made sure it was disconnected from the power. By lunchtime the lamp was working, and Minh could explain why replacing the bulb had made no difference.

The library had expected most visitors to be older people. In fact, nearly half of the forty people who came that day were under thirty. A questionnaire offered one possible explanation. Several younger visitors rented small rooms and had nowhere to keep tools. Being able to use tools at the library mattered more to them than getting a repair for free.

A local newspaper called the morning a success because thirty objects went home in working order. Ruth kept a different record. She asked visitors to contact her a month later if they used their new skills again. Only nine people replied, but one of them was Minh. He had helped his sister check a second lamp. The other visitors may also have used what they learned; the library simply had no information about them. For the next event, Ruth decided to ask people how they preferred to be contacted before they left."""

ENTRY_LISTENING = """Good afternoon. This is Northside Community Radio. Today we're visiting Brookfield School to find out what happened when a group of pupils tried to change the way lunch was served. If you're coming to the open afternoon to see the project, please note one change. The printed invitation says Wednesday the twelfth. The correct day is Thursday the thirteenth. The time, half past two, hasn't changed. Come to the garden gate, please. The main entrance will still be used by classes.

Now, back to the project. Last autumn, pupils noticed that the bin beside the lunch counter was often full of vegetables. At first they thought children disliked the food. But instead of immediately asking the cook to change the menu, they watched the counter for five days. They noticed that every child received the same large spoonful, even those who had already brought some food from home.

The pupils suggested offering a small first portion and allowing anyone to come back for more at no extra cost. The cook agreed to try this on Tuesdays, when the same vegetable soup was usually served. A pupil weighed the leftovers after each lunch. In the first week the bin held twelve kilograms. By the fourth week it held seven. Buying the scales cost the school nothing because a local shop lent them a set.

That's encouraging, but the head teacher pointed out a problem with the comparison. Two classes were away on a trip in the fourth week, so fewer children ate lunch. Next term the pupils will record the number of meals as well as the weight of the leftovers. They want to know how much food is left per person. Finally, if you visit on Thursday, bring your questions, but please leave your lunch box at home. The afternoon ends with a discussion, not a meal."""

ENTRY_ITEMS = {
"reading": """What did Minh bring?|A desk lamp|A library book|A radio
Why did he usually visit the library?|To borrow books|To meet Ruth|To repair tools
What had he tried at home?|Changing the bulb|Replacing the desk|Buying new tools
What had he expected to do during the repair?|Go shopping|Complete a course|Help his sister
What was the card for?|Describing the fault and an earlier attempt|Paying for parts|Booking a shop visit
Why did Ruth ask Minh to stay?|To help him learn the skill|To check his library membership|To have him repair other people's objects
Which action came before inspecting the lamp?|Disconnecting it from power|Buying another bulb|Calling the newspaper
What surprised the organisers?|The number of young visitors|The price of replacement parts|The size of the library
What particularly attracted some younger visitors?|Access to tools they could not store|Meeting a newspaper reporter|Selling old furniture
How did the newspaper judge success?|Number of objects working again|Visitors who replied later|Number of tools lent out
What can we conclude about the people who did not reply?|Their later use of the skills is unknown|None repaired another object|All needed more training
Which title captures the whole passage?|A repair morning and two ways to judge its value|Why libraries should stop lending books|How to choose a safer desk lamp""",
"listening": """Who is presenting the report?|A community radio presenter|A shop assistant|A pupil on a trip
On which day is the event now planned?|Thursday the thirteenth|Wednesday the twelfth|Tuesday the thirteenth
When does it begin?|2:30 in the afternoon|12:30 at lunchtime|3:30 in the afternoon
Which entrance should visitors use?|Garden gate|Main entrance|Kitchen door
What did pupils first think caused the waste?|Children disliked the vegetables|Scales were broken|Lunch was late
What did they do before suggesting a change?|Observed the counter for five days|Ordered new vegetables|Interviewed parents at home
What could children do after a small portion?|Return for more for free|Buy a second ticket|Take the soup home
Why compare Tuesdays?|The soup was usually the same|All classes travelled on Tuesdays|The shop only opened then
By how much did the measured leftovers fall?|Five kilograms|Seven kilograms|Twelve kilograms
Who supplied the scales?|A local shop|The radio station|The head teacher
Why was the fourth week difficult to compare?|Two classes were absent|The menu had disappeared|The scales had been sold
What will the pupils calculate next term?|Leftovers per person|Cost per kitchen worker|Visitors per radio report"""}

# Continue each beginner story in the base form. Questions follow the order of events.
EARLY = {
(1,0,"listening"): ("""When you come inside the library, don't go upstairs. I will wait by the big window on the ground floor. My sister will be there too. Her name is Anna. She has a yellow bag, so she is easy to find. We can look at the pictures in our books together before we go to class.

The classroom is in a different building. It takes ten minutes to walk there. If it rains, we can take the little bus outside the library. You do not need money for that bus. After class I have to go home, but Anna wants to stay and draw. Can you bring one extra pencil for her? Thank you. See you on Monday.""",
"""On which floor will Mai wait?|Ground floor|First floor|Top floor
How can you recognise Anna?|Her yellow bag|Her blue coat|Her red notebook
Where is the classroom?|In another building|Above the library|Beside the window
How long is the walk?|Ten minutes|Twenty minutes|Half an hour
When might they take the bus?|If it rains|If class is over|If Anna is late
Who needs an extra pencil?|Anna|The teacher|The bus driver"""),
(1,0,"reading"): ("""My name is Lily and I help new students at the club. When you arrive, write your first name on a white card. Put it on your shirt. This helps the other students say hello. Our teacher is called Kim. She sits by the window and has a box of coloured paper.

First we draw a picture of something we like. Then we show our pictures to a partner. You can draw a pet or your favourite food. You do not need to be good at art. We finish at four. Parents can wait in the garden, but please tell them to come to the room if it rains. Before you go home, give your name card back to Lily. You can use it next Friday.""",
"""Who helps new students?|Lily|Kim|A parent
What goes on the white card?|Your first name|Your address|The date
Where does Kim sit?|By the window|In the garden|At the gate
Who sees your drawing during the activity?|A partner|A bus driver|Only your parents
When does the club finish?|Four|Three|Two
Why give the card back?|To use it next Friday|To enter a competition|To take it home"""),
(1,1,"listening"): ("""My dad and I will be at the entrance at a quarter to ten. Dad has your ticket, so please wait for us before you go in. The pool is next to the small park. If you come by bus, get off at the stop by the flower shop. The shop is closed on Sunday, but you can see a picture of a red flower above the door.

We change our clothes first. There is a small cupboard for each bag. Keep the key with you. The teacher's name is Sam. He wears a green shirt. After the lesson we can sit in the park and eat the sandwiches Dad is making. I hope you can come!""",
"""When will Ben arrive at the entrance?|9:45|10:15|9:15
Who has the ticket?|Ben's dad|Sam|The shopkeeper
Where is the bus stop?|By the flower shop|Inside the park|Behind the pool
Where should bags go?|In a cupboard|On the bus|Under a tree
How can you recognise Sam?|Green shirt|Red flower|Blue towel
What is planned after swimming?|A picnic in the park|A visit to the shop|Another lesson"""),
(1,1,"reading"): ("""Please buy your ticket from the driver. Children under five can travel free with an adult. The bus stops at the school first and then at the park. The journey from the station to the park takes twenty minutes.

At the park, follow the signs with a picture of a tree. They take you to a small lake. You can sit and eat beside the lake, but you cannot swim there. There is a cafe by the playground. It sells drinks, and there is free water for your bottle. The last bus home leaves the park at five. It waits near the cafe, not by the lake. Please be there five minutes early.""",
"""Who sells tickets?|The driver|The teacher|The cafe owner
Who can travel free with an adult?|Children under five|All school pupils|Everyone with a bottle
Which stop comes before the park?|The school|The playground|The lake
How long is the journey to the park?|Twenty minutes|Five minutes|An hour
Which lake activity is allowed?|Eating beside it|Swimming|Driving
Where does the return bus wait?|Near the cafe|By the lake|Outside the school"""),
(2,0,"listening"): ("""Something nice happened on the way back. At the last stall I saw a woman selling herbs in small pots. I wanted one for my kitchen, but I wasn't sure how to look after it. She showed me a plant with wide green leaves. It needed light, she said, but not too much water. When I told her my kitchen was dark, she suggested putting the pot near the bedroom window instead.

I had enough money left for one pot, but there was no room in my bag. The bread was still warm and I didn't want to put the plant on top of it. The woman agreed to keep the pot for me until Friday. I wrote my name on a piece of paper and left it next to the plant. Next time I'm taking a second bag. I might also go earlier, when the market is less busy.""",
"""What did the last stall sell?|Herbs in pots|Kitchen windows|Egg boxes
Why ask the seller for help?|The speaker was unsure about plant care|The price was missing|The market was closing
Which room had better light?|The bedroom|The kitchen|The bathroom
Why did the plant stay behind?|There was no safe space in the bag|The speaker had no money|The plant had no leaves
How will the seller know who owns it?|A paper with a name|A photo of the bread|A bus ticket
What will the speaker take next time?|An extra bag|A watering can|A kitchen lamp"""),
(2,0,"reading"): ("""Tom read the message while he was walking to the station. He had planned to show Anna a new bookshop before lunch. It closed at two on Saturdays, so there would be no time to visit it together. Instead, he went in alone and asked the owner to keep a copy of a book Anna wanted. The owner agreed to hold it until Monday evening. Tom did not pay for it because he wanted Anna to look at it first.

At the cafe, he chose a table near the door. Anna arrived with a small suitcase and was glad that she did not have to carry it upstairs. Over lunch, Tom told her about the book. She smiled and took a parcel out of her case. It was the same book. Her brother had given it to her the night before. Tom phoned the shop after lunch, and the owner put the copy back on the shelf.""",
"""What was Tom's original plan?|Visit a bookshop together|Travel by train with Anna|Buy a suitcase
Why did that plan change?|The shop would close before they could visit|Anna disliked books|The cafe opened late
How long would the owner keep the copy?|Until Monday evening|Only until lunch|Until next Saturday
Why didn't Tom pay immediately?|He wanted Anna to see it first|He forgot his wallet|The owner was absent
Why was the downstairs table convenient?|Anna had a suitcase|Tom could see the trains|It was the last free table
Why did Tom call the shop?|Anna already owned the book|Anna wanted two copies|The parcel was missing"""),
(2,1,"listening"): ("""There is one more thing you need to know about the hall. The front doors are being painted, so use the door beside the bicycle racks. Our coach will be waiting there with the key. Please don't leave your bicycles in front of that door. People need to get through with their bags.

Inside, we'll spend the first twenty minutes passing the ball in pairs. We can't play a full match because the hall is smaller than our field. Last time we played indoors, a ball hit the clock. Nothing broke, but the coach wants us to use soft balls tonight. She'll bring them herself. At the end of practice, please help put the benches back against the wall. Another group uses the room at seven thirty, and they need the middle of the floor for dancing.""",
"""Which door should players use?|The one near the bicycle racks|The painted front doors|The shop entrance
Who has the key?|The coach|A dancer|A parent
What will players do first?|Pass in pairs|Play a match|Move the clock
Why is there no full match?|The hall is small|No coach is available|Practice starts too late
What will the coach bring?|Soft balls|Water bottles|New benches
Why clear the middle of the floor?|A dance group needs it|The floor is wet|Bicycles will be stored there"""),
(2,1,"reading"): ("""At home Linh opened her bag to take out her exercise book. Instead she found a small box of tea. Her aunt had put it there as a present. Unfortunately, the exercise book was still on the kitchen table at her aunt's house. Linh thought about riding back, but it was already getting dark. Her mother suggested asking for a photo of the page she needed.

Linh called her aunt and explained the problem. Her aunt could take a photo, but she did not know which page to choose. Linh described a picture of two children standing near a bridge. Five minutes later the right page appeared on her phone. She finished her work before dinner. The next morning her cousin brought the book to school because his classroom was just across the road. Linh thanked him and promised to check her bag before leaving next time.""",
"""What did Linh unexpectedly find?|A box of tea|A photo of a bridge|Her cousin's phone
Where was her exercise book?|On her aunt's table|In her classroom|On the bike
Why didn't she cycle back?|It was getting dark|The bike was broken|She had lost the address
What did her mother suggest?|Ask for a photo|Wait until school|Copy another student's answers
How did her aunt identify the page?|From the picture Linh described|From its colour|From a page number
Who returned the book?|Her cousin|Her mother|Her teacher"""),
}

