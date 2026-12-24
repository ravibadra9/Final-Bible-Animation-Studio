"""The editor's decision for every sentence -> analysis.json.   n | feeling | device | meaning | we see | why | moves | sound"""
import json; from pathlib import Path
T='''0|shock|rip|the day may be wrong|Dec 25 pages are torn off, year after year, until a big ?|a whole life of the same page|pages fly off|paper rips
1|curious|spread|so many people keep it|one candle becomes a sea of candles, 2 BILLION|one feast lit by so many people|lights spread|soft choir
2|tense|redacted|nobody wrote the date|a birth note where the date is blacked out|a missing fact looks blacked out|bar stays closed|thud
3|serious|boxes|the writers don't say it|MATTHEW x, LUKE x|two witnesses are ticked off|two red crosses|clicks
4|shock|pen|the old list has no December|a hand writes April 19, May 20, and DEC 25 stays away|a list is written by hand|hand writes, then stops|pen, low boom
5|curious|desk|we become detectives|a case file on a desk, the hooded detective|a case is opened on a desk|photos slide in|page, click
6|tense|figure|three dates are suspects|three calendar pages in a police line-up|dates stand like suspects|lamp goes on|hammer
7|curious|=|first suspect|the blue December page steps forward|he gets his number|page jumps forward|stamp
8|funny|=|second suspect|the green spring page steps forward|he gets his number|page jumps forward|stamp
9|wonder|reveal|the unknown suspect|a dark shape becomes the orange September page|nobody knows this one yet|dark shape lights up|riser
10|tense|three|the viewer must choose|three panels, PICK ONE|exactly three choices for you|panels slam in|three hits
11|funny|scale|a bet between us|a scale, YOU and ME|two sides of one bet|scale swings|coin
12|tense|hourglass|a short time|an hourglass, 8 MINUTES|the bet has a time limit|sand runs|ticking
13|funny|fork|I win, you subscribe|a road splits, SUBSCRIBE lights up|two ways the bet can end|walks to one side|ding
14|joy|figure|you win, you like|LIKE sign, a golden crown lands on the detective|the winner gets a crown|crown lands|sparkle
15|curious|lock|a promise is locked, a witness waits|a big lock closes on the choice|lock it in, literally|lock snaps|lock click
16|shock|figure|an old man lost his voice|the priest covers his mouth|we must see his silence|he shakes|silence, wind
17|curious|magnify|one small line is the clue|a glass turns HIS JOB into THE CLUE|small line, big meaning|glass moves over|sparkle
18|fear|plumb|a famous clue is wrong|a stone hangs beside a crooked wall|it looks straight but is crooked|wall is crooked|thud
19|awe|portal|an angel will say it|a circle opens, an angel in the night|a promise from another world|circle grows|choir
20|serious|crowd|many miss it|a crowd walks past the open Bible|people pass by the answer|crowd moves|steps
21|calm|medal|the sheep clue|round badge CLUE 1 with sheep|we start the first clue|badge pops|pop
22|calm|figure|night near Bethlehem|dark hills and the town|the place of the story|slow camera|crickets
23|wonder|verse|Luke's words|the Bible page with the shepherds|the verse is the evidence|words light up|page turn
24|serious|echo|the whole night|the words ALL NIGHT ring on|the word outside matters here|rings of the word|crickets
25|tense|figure|is that possible in December|the blue December page over the field|first suspect is tested|page drops in|thud
26|fear|meter|winter is cold and wet|a thermometer falls over wet sheep, COLD, RAIN|cold is measured and felt|the level falls|wind, thunder
27|sad|figure|people in the cold rain|a shivering crowd in the square|the Bible shows that winter|people shiver|rain, wind
28|sad|verse|Ezra's words|the page of Ezra with GREAT RAIN|the verse is the evidence|words light up|page turn
29|funny|seal|it seems finished|a letter with the seal CASE CLOSED|a closed case is sealed|seal is pressed|stamp
30|serious|tv|many stop here|a TV shows the sheep and goes on pause|videos end at this point|picture stops|click
31|tense|curtain|there is more|a curtain opens for a second witness|the next witness comes on stage|curtain opens|curtain
32|curious|chips|two kinds of sheep|two chips, KIND 1 and KIND 2|two kinds, two chips|chips turn|pops
33|calm|steps|some come home|footprints from the field to the house|they really walk home|prints appear|soft steps
34|wonder|sundial|some stay all year|the sun runs around, ALL YEAR|a whole year outside|shadow runs|tick
35|curious|depth|we don't know which|we go deeper: WHICH KIND?|the question goes one step deeper|camera dives|whoosh
36|serious|tug|no side wins|a rope between PROVEN and IMPOSSIBLE, nobody wins|it pulls to neither side|rope stays in the middle|creak
37|angry|chain|we let this clue go|the chain THE SHEEP breaks|we drop the clue|chain breaks|clang
38|hope|ruler|we need a counter|a ruler with nine months|months must be measured|finger moves on|ticks
39|curious|reveal|a new witness|a dark shape becomes the old priest|we meet him now|light goes on|riser
40|warm|file|who he is|a file: old, a priest, no children|facts about one person|facts are typed|typing
41|awe|step|he goes in alone|the viewer steps into the temple with him|the viewer should be there|we walk in|flame
42|shock|bloom|the angel is there|golden light opens and an angel stands there|everything changes in one moment|light blooms|choir
43|awe|verse|the angel's words|the page of Luke with the angel|God's promise in full|words light up|page turn
44|sad|figure|he loses his voice|the priest opens his mouth, no sound|doubt has a price|he shakes his head|wind
45|funny|phone|the witness can't talk|a chat where he only sends dots|a silent man in our time|dots appear|pops
46|curious|lamp|there is a note about him|a lamp finds a small line in the dark|we search for the clue|light moves|flame
47|curious|verse|the note about his team|the page with ABIJAH marked|the key words of the case|words light up|page turn
48|funny|rain|it sounds boring|old names fall like rain|names nobody remembers fall like rain|words fall|soft ticks
49|wonder|flap|the name is a date|the board turns ABIJAH into A DATE|a name becomes a time|letters flip|clicks
50|serious|figure|they took turns|a row of priests, only one group in light|we see the turns|light moves|whoosh
51|awe|crowd|24 teams|a mass of priests, 24 TEAMS|so many need an order|crowd fills up|drum
52|calm|timeline|week after week|coloured weeks, one team after another|time goes in steps|marker jumps|ticks
53|curious|ledger|the list exists|a sheet with the title THE LIST|names on a list|lines are written|pen
54|tense|=|we count the teams|TEAM 1, TEAM 2, TEAM 3 are written|we count along with the voice|line by line|typing
55|wonder|verse|the eighth is his|the page with EIGHTH and ABIJAH|the verse is the proof|words light up|page turn
56|shock|ring|number eight|a giant 8 with a red ring|one number must be marked|ring is drawn|stamp
57|hope|domino|one fact gives the next|stones: TEAM 1, TEAM 8, JOHN fall|each fact pushes the next|stones fall|clicks
58|hope|arrowshot|from him to Jesus|an arrow flies from ZACHARIAS to JESUS|it leads straight to Jesus|arrow flies|whip
59|joy|figure|we count together|our presenter lifts his hand, COUNT WITH ME|he invites the viewer|he points|pop
60|calm|compass|the year starts in spring|the needle of the year points to SPRING|the year is a circle|needle turns|ticks
61|curious|flap|to team eight|the board turns TEAM 1 to TEAM 8, then JUNE|we jump through the teams|letters flip|clicks
62|curious|=|it is June|JUNE stands on the board|the first result of our count|letters stop|stamp
63|warm|steps|he goes home|footprints from the temple to his house|he really walks back home|prints appear|soft steps
64|joy|verse|she is expecting|the page with Elizabeth|the verse is the proof|words light up|page turn
65|wonder|seed|John's life begins|a small seed grows, JUNE|a life begins small|plant grows|sparkle
66|curious|medal|second clue|badge CLUE 2 with the angel|we go on to the next clue|badge pops|pop
67|awe|verse|Gabriel is sent|the page with SIXTH MONTH|the verse is the proof|words light up|page turn
68|warm|figure|it is her sixth month|Elizabeth with a round belly, MONTH 6|whose sixth month it is|belly glows|soft bell
69|tense|rip|half a year goes by|June to December are torn off|months go one by one|pages fly off|paper rips
70|awe|figure|Gabriel comes to Mary|the angel in front of Mary|the holy moment itself is shown|light falls on her|choir
71|shock|depth|look closely|we dive: SEE IT? DECEMBER!|a second look goes deeper|camera dives|riser
72|wonder|window|December is there|a pane of the Why Window lights up blue|a part of the answer is found|pane lights up|glass note
73|serious|peel|not his birth|the sticker HIS BIRTH is peeled, NOT YET|the first thought is wrong|sticker comes off|paper
74|awe|heart|his life begins|a heart opens, HIS LIFE BEGINS|life begins under a heart|doors open|heartbeat
75|curious|pen|nine more months|a hand writes + 9 MONTHS|it is only a simple sum|hand writes|pen
76|tense|figure|months go by|eight month names jump up fast|we feel the counting|names jump|eight ticks
77|shock|=|it is September|the orange page fills the picture|the big result of the count|page slams|boom
78|tense|figure|third suspect|September steps forward in the line-up|he is the main suspect now|steps forward|hit
79|warm|figure|a warm night|Mary and the baby on a golden evening|another kind of Christmas picture|slow camera|crickets
80|wonder|constel|something more beautiful|stars draw a sign|a hint from above|stars connect|sparkle
81|joy|figure|the feast|the town full of green huts|we see the feast|camera glides|soft bell
82|warm|hourglass|seven days|a family in a hut, 7 DAYS|the days are counted|sand runs|tick
83|awe|cinema|God in the tent|the desert, a tent of light in the middle|a memory like a film|film picture|wind
84|calm|echo|listen well|the word LISTEN rings|we make the ear ready|rings of the word|bell
85|awe|verse|John's words|the page with FLESH and LIVED|the verse itself is the proof|words light up|page turn
86|wonder|geode|the Greek word|a stone breaks: PUT UP HIS TENT|the word has a treasure inside|stone breaks|crack
87|joy|ladder|God comes down to us|a ladder from HEAVEN to US|he moves in with us|light goes down|choir
88|curious|venn|feast and birth together|two circles, HIS BIRTH and THE TENTS|do they belong together|circles meet|whoosh
89|joy|puzzle|it would fit|four pieces make one picture|the feast fits September perfectly|pieces click|clicks
90|serious|truth|it is not proof|our stamp: SOME BELIEVE|we say how sure we are|stamp lands|stamp
91|funny|scale|the bet goes on|the scale of the bet swings|we check the bet|scale swings|coin
92|tense|figure|it will hurt|our presenter stops us|he takes back his own clue|hand up|low boom
93|angry|arrows|we attack our clue|arrows fly at the list|it is a real attack on it|arrows fly|swords
94|curious|desk|the list again|the list on the detective's desk|we check it twice|glass moves|page
95|serious|ruler|24 is not enough|a ruler of 50 weeks, only 24 filled|the year is longer|marker stops|ticks
96|wonder|mirror|every team twice|priests and their mirror picture, TWICE|the same team comes back|picture appears|pop
97|tense|chips|which time|two chips, TIME 1? TIME 2?|two answers are possible|chips turn|pops
98|shock|figure|then it is March|the green spring page slams in|a new result changes the case|page slams|boom
99|funny|=|spring is happy|the green page dances|the second suspect is glad|page rocks|pop
100|fear|tangle|more trouble|a knot of string gets tighter|the problem gets bigger and bigger|string turns|creak
101|curious|compass|the start is not sure|the needle swings to AUTUMN|the start could be elsewhere|needle swings|ticks
102|wonder|rewind|1,600 years back|we go back to the preacher|we travel in time|picture rewinds|whip
103|awe|veil|the great day|the temple curtain opens, the priest inside|the day behind the curtain|curtain opens|curtain
104|tense|boxes|his count|+6 MONTHS, +9 MONTHS are ticked|he counts like we did|ticks appear|clicks
105|shock|figure|December 25 again|the blue page slams in, DEC 25|the first suspect is back|page slams|boom
106|serious|three|one clue, three days|three panels with three pages|the clue has exactly three results|panels slam in|three hits
107|tense|mask|who is lying|a mask: WHO IS LYING?|we suspect a liar|mask turns|riser
108|calm|figure|Luke is honest|Luke writes at his desk|we see the writer|he writes|pen
109|awe|stitch|two babies, one plan|Elizabeth and Mary are sewn together|two stories belong together|thread pulls|thread
110|warm|mend|honest and imperfect|a broken jar is mended with gold|honest is better than perfect|gold runs in|sparkle
111|fear|plumb|the year is wrong too|a stone hangs beside THE YEAR, crooked|even the year is crooked|wall is crooked|thud
112|curious|figure|year one|the baby with a sign YEAR 1|it is what everybody thinks|sign drops|pop
113|funny|=|no, he wasn't|a red cross on the sign|a short clear no|cross is drawn|stamp
114|calm|figure|a monk counts|the monk counts on his fingers|the man behind our years|fingers move|pen
115|funny|phone|we still use it|a phone shows 2026|his count is in your hand|message pops|pop
116|shock|figure|he missed|the monk and the word MISSED|the mistake in one word|word slams|boom
117|tense|figure|Herod was alive|the angry king over Bethlehem|he is part of the story|king points|low boom
118|serious|tablet|he died in 4 B.C.|two stones: HEROD DIED, 4 B.C.|like the stone on a grave|letters appear|stone
119|wonder|ring|6 to 4 before Christ|numbers in a row, 6 to 4 are ringed|these years are marked|ring is drawn|pen
120|funny|magnify|the calendar is wrong|a glass turns IMPOSSIBLE into A WRONG COUNT|we look closer at the mistake|glass moves over|sparkle
121|sad|figure|day and year are lost|the viewer in front of a big empty page|the viewer feels it|page is empty|wind
122|curious|maze|how did it win|a way through a maze, DECEMBER?|the way was long|line runs|ticks
123|wonder|figure|the first record|a Roman book opens, 354|the oldest sure proof|book opens|page turn
124|serious|rings|300 years later|rings of a tree: 100, 200, 300 years|time grows in rings|rings grow|low drum
125|tense|seal|the verdict|a letter with the seal VERDICT|a judge opens the letter|seal breaks|crack
126|sad|evidence|nothing is proven|three cards, NOT PROVEN on each|the proofs are laid out|cards land|three thuds
127|curious|=|not impossible|the December card shines a little|the first suspect stays possible|card glows|ding
128|calm|truth|we don't know|our stamp: WE DON'T KNOW|we say how sure we are|stamp lands|stamp
129|wonder|window|the last question|the Why Window glows in the dark|the big question opens|light grows|glass note
130|calm|figure|Luke is exact|Luke writes and looks up|he knows the details|he writes|pen
131|serious|pile|he names them all|photos: EMPEROR, GOVERNOR, PRIEST'S TEAM|examples one after another|photos land|paper snaps
132|sad|peel|but no date|the sticker THE DATE is peeled, EMPTY|the place is empty|sticker comes off|paper
133|serious|timeline|the other end|a line of his life, from BIRTH to CROSS|we go to the end|marker runs|ticks
134|sad|figure|we know that day|the cross at sunset, PASSOVER|this day is known|slow camera|low choir
135|warm|verse|remember this|the page with DO THIS IN MEMORY OF ME|it is his own command to us|words light up|page turn
136|hope|fork|table, not birthday|a road splits: A TABLE, A BIRTHDAY|he chose what we remember|walks to the table|ding
137|curious|lamp|maybe, maybe|a lamp looks at an empty wall|we search and find no reason|light moves|flame
138|serious|redacted|no reason is given|a page, WHY NO DATE is blacked out|the reason stays hidden|bar stays closed|thud
139|hope|portal|the promise|the circle opens again, the angel|the promise from the start|circle grows|riser
140|awe|bloom|light in the night|shepherds, and the night turns to gold|the night becomes light|light blooms|choir
141|tense|=|listen now|the angel lifts his hand, NOW LISTEN|we hold our breath|hand goes up|silence
142|joy|verse|the angel's words|the page with TODAY in gold|the answer in the Bible|words light up|page turn
143|shock|knock|did you hear|DID YOU HEAR IT? knocks|it knocks at our mind|rings on the door|three knocks
144|tense|domino|none of them|NOT DECEMBER, NOT SEPTEMBER fall|the suspects fall one by one|stones fall|clicks
145|awe|fireword|today|the word TODAY burns in gold|it is heaven's own word|word burns|big choir
146|joy|window|the only date|the whole Why Window lights up|the question is answered|all panes light up|glass chord
147|curious|slices|cold or warm|the same mother in rain and in sun|two possible nights at once|pictures slide|whoosh
148|calm|=|we don't know|WE DON'T KNOW in small letters|a quiet honest word|letters appear|soft bell
149|joy|figure|they hurry|the shepherds run to the town|they did the right thing|they run|running steps
150|warm|heart|remember him|a heart opens, HIM|it is about him|doors open|heartbeat
151|calm|dove|not lost|a dove, NOT LOST|peace for those who don't keep it|dove flies|wings
152|hope|wall2|the birth is real|the wall WRONG DATE falls, the baby is there|the date can't hide him|wall falls|stones fall
153|warm|cinema|a real mother|Mary lays the baby down, like a film|a quiet real moment|film picture|lullaby bell
154|awe|spread|he changed the world|one light becomes a whole world|from one night to everybody|lights spread|choir
155|funny|figure|the bet ends|the detective with the glass|we come back to the bet|he looks up|coin
156|joy|figure|I won|SUBSCRIBE button is pressed|the clear thing to do|button is pressed|ding
157|joy|figure|you won|the detective gets the crown, YOU WON, LIKE|the winner gets a crown|crown lands|sparkle
158|curious|board|your answer|a board with the three suspects|the whole case on one board|cards turn|pops
159|tense|lock|still open|a big lock opens|one question is still closed|lock opens|lock click
160|curious|gift|the other film|the wrapped present with six layers|it is the present from that film|present shakes|riser
161|warm|=|watch it|the present glows, an arrow to the next film|it waits for the viewer|present glows|sparkle'''
P=Path(__file__).parent/"analysis.json"; J=json.loads(P.read_text(encoding="utf8")); R=[l.split("|") for l in T.split("\n")]; assert len(R)==len(J["lines"])==162
for q,r in zip(J["lines"],R):
    assert int(r[0])==q["n"] and len(r)==8,r; q.update(dict(zip(["feeling","device","meaning","shows","why","moves","sound"],r[1:])))
SAY={10:"[tense]",42:"[whispers]",145:"[in awe]"}
for n,t in SAY.items(): J["lines"][n]["say"]=t
J["film"]=dict(one_line="Three dates are suspects for the birthday of Jesus; nobody can prove one, but the angel named the only date that counts: today.",master_picture="Three calendar pages in a police line-up (December blue, spring green, September orange) and the Why Window that fills at 72, 129 and 146.",secret="The angel says the date out loud: promised at 19, opened at 142 to 146 with the word TODAY.",feeling_curve="shock, a playful bet, the broken sheep clue, wonder with the silent priest, the joy of counting to September, then the crack, honest verdict, awe at TODAY, warm end with the bet settled",colours="blue December, green spring, orange September, dark night for the detective, gold for the angel",speed="very quick first 45 seconds, calm in the temple, fast counting, one held silence before TODAY")
P.write_text(json.dumps(J,ensure_ascii=False,indent=1),encoding="utf8"); print("decided")
