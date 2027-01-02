"""Shot list. Each row: (first words of the shot, STYLE image, references to attach, scene).
scene None + card = built in the edit. same='NNN' reuses an earlier image. label = date label added in the edit."""
import json,re,os
H=os.path.dirname(os.path.abspath(__file__))
CH=[]  # chapter starts (shot index, title)
S=[]
def ch(t): CH.append((len(S),t))
def s(a,sty=0,refs='',scene=None,**k): S.append(dict(a=a,sty=sty,refs=refs.split(),scene=scene,**k))

ch('Cold open: the ice ship')
s('in 1833 a ship',6,'','Wide shot of a large three-masted wooden sailing ship leaving a snowy New England harbour in winter, wooden docks with barrels and snow, grey sky. Leave the upper left corner as plain sky.',label=('BOSTON, 1833','ICE FOR INDIA'))
s('carrying 180 tons',5,'','Close view inside the ship’s wooden cargo hold, packed tight with large clear blue-white blocks of ice, sawdust and straw stuffed between them, one oil lantern hanging.')
s('it was headed for india',4,'','MAP DIAGRAM on a plain warm cream background: simplified brown land shapes of the Atlantic and Indian Oceans with pale blue sea, one dashed curved orange route from the north-east coast of North America, around the southern tip of Africa, to India, a tiny sailing ship on the route. Shapes only, no labels.')
s('four months later',1,'001','Wide shot of the same three-masted wooden sailing ship alone on a flat glittering tropical ocean under a huge blazing sun, heat haze on the horizon.')
s('it arrived',1,'001','Wide shot of the three-masted wooden sailing ship anchored at a hot Indian river port in the 1830s, palm trees, pale stone warehouses, small wooden boats, dusty golden light.')
s('and there was still ice',2,'','Medium shot on a hot sunny dock. Four Indian dock workers in simple white cotton clothes and turbans gather around one large shining block of ice on the planks and stare at it in amazement, mist drifting off it. Drawn respectfully.')
s('no refrigerator no electricity',2,'DUD R1','Medium-wide shot. DUD stands in an old 1850s farmhouse kitchen and stares at a completely empty space against the wall, scratching his beanie.')
s('just wood sawdust',5,'','Close still life on a workbench: a few rough wooden planks, a hand saw and a big soft pile of pale sawdust, warm light from a window.')
s('and a very good idea',5,'DUD','Medium shot. DUD taps the side of his own head with one black circle hand, standing beside a big block of ice in a dim wooden shed.')
s('so how did they do it',1,'DUD','Medium shot. DUD sits on top of a big melting block of ice in a sunny summer field and looks straight at the viewer, deadpan.')
s('and how did an ordinary family',2,'R1','Medium-wide shot of an 1850s farm family, mother, father and two children, sitting at a wooden kitchen table with bread, a milk jug, butter and a roast. They look at the food with worry.')
s('long before the kitchen fridge',5,'R1','Close view of old wooden kitchen shelves: clay crocks, a tin milk pail, a cloth-covered cheese, a bowl of eggs, late daylight.')

ch('Bill has a problem')
s('this is bill',1,'DUD','Full shot. DUD stands on the porch of an 1850s wooden farmhouse in bright hot summer, green fields behind, holding a jug of milk. Leave the upper left corner as plain sky.',label=('JULY, 1850s','BILL’S FARM'))
s('and bill has a problem',1,'DUD','Close-up of DUD’s face in strong summer sun, big sweat drops, tired deadpan eyes looking sideways at a milk jug he holds next to his head.')
s('this morning he had',5,'R1','Close-up of a full jug of fresh white milk on a wooden kitchen table in soft cool morning light, a few dew drops on the jug.')
s('by tonight it may smell',5,'','Close-up of the same kind of milk jug next to a worn-out old leather boot on a wooden table in orange evening light, the same faint greenish smell lines rising from both, two flies.')
s('here s why',2,'DUD R1','Medium shot. DUD leans over the milk jug on the kitchen table and looks inside through a large round magnifying glass.')
s('warm food is a playground',4,'','DIAGRAM on a plain warm cream background: a big magnifying glass circle showing a cheerful playground full of small round cartoon bacteria in green and purple, on swings, a slide and a seesaw, in pale milk.')
s('between 40 and 140',card='receipt',head='WARM FOOD',lines=['40 TO 140°F','BACTERIA CAN','DOUBLE IN','20 MINUTES'])
s('by supper time there s',4,'','DIAGRAM on a plain warm cream background: side cutaway of a glass milk jug with a whole tiny crowded town inside the milk, little houses, streets and dozens of small round cartoon bacteria.')
s('bill doesn t know',2,'DUD R1','Medium shot. DUD sits at the farmhouse kitchen table and shrugs, both black circle hands raised.')
s('he only knows what',2,'DUD R1','Medium shot in the farmhouse kitchen. THE GRANDMOTHER wags one finger at DUD, who stands in front of her with his shoulders down, listening.')
s('cool food lasts',card='notebook',lines=['COOL','FOOD','LASTS.'])
s('so every day bill',1,'DUD','Wide shot. DUD runs across a hot summer farm field from left to right hugging a milk jug, a huge low sun behind him, dust under his feet.')
s('and his first weapon',1,'','Wide shot of a green farm backyard in summer: a narrow clear stream winding through tall grass from a small rocky slope, farmhouse at the side. No people.')

ch('The spring house')
s('it s a spring',5,'','Close-up of clear cold water bubbling out between mossy grey rocks into a tiny pool, ferns around it, cool shade.')
s('cold water coming straight',5,'DUD','Close-up. One thin black line arm comes in from the left edge with its black circle hand dipped into clear running spring water between mossy rocks. Only the arm is visible.')
s('a pond warms up',1,'','Wide shot of a still pond in full summer sun, shimmering warm haze over the water, three sleepy ducks, dry yellow grass around it.')
s('but water from deep',4,'','DIAGRAM on a plain warm cream background: cutaway of the ground with a grassy surface, hot orange sun above, layers of soil and rock, and a cool blue layer of water deep below that rises through a crack to a small spring. Blue arrows follow the water. No labels.')
s('it stays cool even',1,'DUD','Medium shot. DUD kneels beside the rocky spring in hot sun and drinks from a tin cup, his breath slightly visible from the cold water.')
s('so farmers built',1,'','Wide shot of a small low stone house with a mossy shingle roof built right over a stream at the foot of a green slope, water flowing out through a low arch in its wall, summer trees. No people.')
s('they called it a spring house',1,'DUD 031','Medium shot. DUD pulls open the heavy plank door of the small stone spring house, cool dark interior behind it, hot bright summer outside.')
s('step inside and it feels',2,'DUD R2','Medium-wide shot inside the spring house. DUD stands just inside the door, shoulders relaxed, his breath visible in the cool air, sunlight behind him.')
s('water runs through',2,'R2','Wide view inside the spring house: stone walls, a straight shallow channel of clear running water down the middle of the stone floor, cool blue-grey light. No people.')
s('and standing in that water',5,'R2','Close-up of heavy round clay crocks with wooden lids standing in a stone channel, clear cold water flowing up to their necks.')
s('the water carries',4,'','DIAGRAM on a plain warm cream background: cutaway of one clay crock of milk standing in flowing blue water. Short orange arrows leave the crock into the water, long blue arrows show the water flowing past. No labels.')
s('no fuel no moving',same='034')
s('and on the shelves',5,'R2','Close-up of a wooden shelf on a cool stone wall with pats of yellow butter on a plate, a basket of brown eggs and a small covered crock.')
s('no spring then use',1,'DUD','Medium-wide shot. DUD stands beside a round stone well with a wooden roof and a rope on a crank, in a dry summer farmyard, looking down into it.')
s('some families put their',5,'DUD','Close-up. Two black circle hands on thin black line arms tie a thick rope around the neck of a clay crock full of butter on the stone edge of a well.')
s('and lowered it down',5,'','View from above straight down a deep round stone well: a clay crock hanging on a rope, going down into darkness, a small shine of water at the bottom.')
s('just tie a good knot',5,'','Extreme close-up of a thick neat knot in a rope on the rough stone edge of a well.')
s('because nobody wants',1,'DUD','Medium-wide shot. DUD leans over the edge of the stone well holding a long fishing rod, its line going down into the well, deadpan face.')
s('but a spring house is small',same='031')
s('it can t feed',6,'','Wide shot of a lonely 1850s wooden farmhouse in deep winter snow, one thin line of chimney smoke, bare trees, grey sky. No people.')
s('for that bill has',1,'DUD','Full shot. DUD stands at the foot of a grassy hillside in autumn, holding a shovel on his shoulder and looking at the hill.')

ch('The root cellar')
s('dig a hole and',1,'DUD','Medium shot. DUD stands chest-deep in a square hole in a field, throwing a shovelful of dark soil up and out.')
s('the deeper you go',4,'','DIAGRAM on a plain warm cream background: one tall cutaway of the ground. The surface is split, left half hot summer with a sun, right half snowy winter. Below, the soil layers become the same calm even brown colour on both sides. No labels.')
s('about 10 feet down',5,'','Close view at the bottom of a deep earth pit: smooth cool soil walls with small stones, the foot of a wooden ladder, an old thermometer without numbers hanging on the wall.')
s('the earth is a giant',1,'','Whimsical wide shot: a green hill tucked in under an enormous patchwork quilt like a sleeping person, fields and tiny trees around it, soft evening light.')
s('in summer it keeps',4,'','DIAGRAM on a plain warm cream background: cutaway of a small room inside a green summer hill, big sun above, orange arrows bounce off the soil and stay outside, the room inside is cool pale blue. No labels.')
s('in winter it keeps',4,'051','DIAGRAM on a plain warm cream background: the same cutaway of a small room inside the same hill, now covered in snow, blue arrows bounce off the soil and stay outside, the room inside is calm and not frozen. No labels.')
s('so bill digs a room',1,'DUD','Medium-wide shot. DUD pushes a wheelbarrow full of soil out of a timber-framed doorway dug into the side of a grassy hill.')
s('this is the root cellar',1,'','Medium-wide shot of a finished root cellar from outside: a sturdy plank door in a stone frame set into a green hill, grass growing over the roof, a small wooden vent pipe on top. No people.')
s('a good one stays',card='receipt',head='ROOT CELLAR',lines=['32 TO 40°F','ALL WINTER'])
s('that s close to the inside',5,'','Close view of an open modern refrigerator full of milk, vegetables and eggs, cold white light shining out, in a dim modern kitchen.')
s('in go the potatoes',2,'DUD R3','Medium-wide shot inside the root cellar. DUD carries a big basket of potatoes and cabbages down the last wooden step.')
s('the carrots get',5,'R3','Close-up of a wooden box of damp brown sand with bright orange carrots laid in neat rows, not touching each other, half covered by the sand.')
s('that way they stay crisp',2,'DUD R3','Medium close-up in the root cellar. DUD bites the end off a fresh crisp carrot, small orange bits flying.')
s('instead of turning to rubber',2,'DUD R3','Medium close-up in the root cellar. DUD holds up a limp old carrot that bends down like rubber, one eyebrow raised.')
s('but there is one troublemaker',5,'R3','Dramatic close-up of one single shiny red apple sitting alone on top of an upturned barrel in the dark root cellar, lit by one lantern like a suspect.')
s('apples give off',4,'','DIAGRAM on a plain warm cream background: one red apple on the left sending soft wavy pale green gas lines to the right, toward a bunch of carrots and a pile of potatoes. No labels.')
s('it can make carrots',2,'DUD R3','Close-up of DUD in the root cellar with a bitten carrot in his hand, face screwed up, eyes squeezed shut, wobbly mouth.')
s('and it can make potatoes',5,'R3','Close-up of a pile of old potatoes in a wooden bin with long pale sprouts growing out in all directions.')
s('so the apples get',5,'R3','Medium shot of one wooden barrel full of red apples standing all alone in the far corner of the root cellar, a wide empty floor between it and the other bins.')
s('like the kid who',2,'','Medium-wide shot of an old one-room schoolhouse. One boy sits on a stool in the corner facing the wall, still turning his head and talking, while the other children look at him from their desks.')
s('now bill has vegetables',2,'DUD R3','Medium shot. DUD stands in the middle of the full root cellar holding up a lit lantern, bins of vegetables all around him.')
s('but for the hottest',1,'DUD','Medium shot. DUD is slumped in a wooden chair in a scorching summer yard, arms hanging down, sweat drops, heat haze.')
s('real ice in the middle',5,'','Close-up of one clear sparkling block of ice sitting on bright green summer grass with daisies, sun shining through it, a few drops of water.')
s('and the only time',6,'DUD','Medium shot from inside a doorway. DUD opens the farmhouse door and looks out at a violent white snowstorm, snow blowing in over the floor.')

ch('The ice harvest')
s('january the lake',6,'','Very wide shot of a big frozen lake in hard winter daylight, snowy pine hills around it, pale empty ice, grey-blue sky. No people. Leave the upper left corner as plain sky.',label=('JANUARY','THE ICE HARVEST'))
s('and the wind could',6,'','Medium shot of the side of an old red barn in strong winter wind, strips of red paint peeling off and flying away with the snow.')
s('perfect',6,'DUD','Close-up of DUD outdoors in the cold, frost on his beanie, hair and scarf, small icicle on the burnt match, completely deadpan.')
s('because ice is a crop',6,'R4','Wide shot of the frozen lake with cut ice blocks lying in long straight rows like a planted field, a few workers in dark coats far away.')
s('just like corn',1,'','Wide shot of a golden corn field in autumn with long straight rows and a wooden farm cart at the edge, composed with straight rows leading to the horizon.')
s('first somebody drills',6,'DUD R4','Medium shot. DUD turns a tall hand-cranked iron ice drill into the surface of the frozen lake, ice chips around the hole.')
s('this step is important',6,'DUD R4','Medium shot. DUD stands very still on the lake ice, arms out for balance, looking down at long thin cracks spreading under his feet, raised eyebrows.')
s('then comes the horse',6,'R4','Medium-wide shot. A strong brown horse in harness pulls a heavy iron ice plow with a row of sharp metal teeth across the frozen lake, THE ICE CREW man in a dark coat guiding the handles, breath visible.')
s('it was developed in 1825',2,'','Medium shot in a wooden workshop. A man of the 1820s with side whiskers, a dark coat and rolled-up sleeves stands proudly beside an iron ice plow with sharp teeth, tools on the wall behind.')
s('and it scratched',6,'R4','High view from above of the frozen lake scored with a perfect grid of straight lines like a giant checkerboard, a tiny horse and a tiny man at one edge.')
s('after that come the men',6,'R4','Medium-wide shot. Three men of THE ICE CREW stand in a row on the lake, pushing long upright ice saws with wooden handles down through the ice.')
s('they cut along',5,'R4','Close-up of a long toothed steel ice saw cutting along a straight scored line in thick blue ice, water and ice crumbs around the blade, one block starting to float free.')
s('ready to be pulled',6,'R4','Medium-wide shot. Two men of THE ICE CREW use long poles with iron hooks to pull floating rectangular ice blocks along a dark open water channel toward the shore.')
s('it looks peaceful',same='071')
s('it was not',6,'DUD R4','Close-up of DUD on the frozen lake, raised eyebrows and small open mouth, looking at something off to the right.')
s('a single block could',6,'DUD R4','Medium shot. DUD strains to lift a huge block of ice, nearly as tall as he is, with big iron tongs. The block does not move.')
s('if it slid the wrong',6,'DUD R4','Medium-wide shot. A huge ice block slides fast down a wooden ramp while DUD jumps out of its way, arms up.')
s('men fell in',6,'R4','Medium-wide shot. Men of THE ICE CREW run across the lake with ropes and a ladder toward a dark hole in the ice, one man holding on to the edge, his hat floating. Tense but not graphic.')
s('horses fell in too',6,'R4','Medium-wide shot. Five men of THE ICE CREW pull hard on ropes to help a brown horse climb out of the water onto the ice. The horse is alert and getting out safely. Not graphic.')
s('and all of this was',5,'','Close-up of one tiny last piece of ice in a puddle on a sunny wooden plank, almost completely melted.')

ch('The ice house')
s('now bill has a mountain',6,'DUD','Wide shot. DUD stands tiny in front of an enormous stack of ice blocks beside the frozen lake, looking up at it.')
s('and summer is coming',1,'R4','Wide shot of the same lake in early spring: open blue water, last patches of snow, first green grass and yellow flowers, warm sun. No people.')
s('so how do you stop',1,'DUD','Medium shot. DUD squats beside a dripping block of ice in spring sun and watches one drop fall, hand on his chin.')
s('you don t keep the cold',card='note',lines=['DON’T KEEP','THE COLD IN.','KEEP THE','HEAT OUT.'])
s('bill s ice house has',1,'','Medium-wide shot of a tall windowless wooden ice house with a steep shingle roof and one small thick door high on the front, in the shade of big green summer trees. No people.')
s('the space between them',4,'','DIAGRAM on a plain warm cream background: cutaway of the corner of a wooden building showing two plank walls, one inside the other, with the wide gap between them filled with pale sawdust, blocks of ice inside. No labels.')
s('sawdust looks like garbage',1,'','Wide shot of an old water-powered sawmill with an enormous messy heap of pale sawdust beside it, stacked planks, logs in the stream.')
s('but between all those',4,'','DIAGRAM on a plain warm cream background: a big magnifying glass circle showing curly pale wood shavings and sawdust crumbs with many small round pale blue pockets of air trapped between them. No labels.')
s('and heat has a very',4,'096','DIAGRAM on a plain warm cream background: thick cutaway wall filled with sawdust in the middle, big orange arrows arrive from a sun on the left and fade out inside the sawdust, clear ice blocks stay cold on the right. No labels.')
s('it s the same reason',6,'DUD','Medium shot. DUD stands in the snow wearing an absurdly huge puffy winter coat over his line body, only his head, hands and feet sticking out, deadpan.')
s('the blocks are stacked',2,'R5','Wide view inside the ice house: big ice blocks stacked tight like bricks up to the rafters, sawdust around the edges, cold blue light from one small high door. No people.')
s('then everything gets covered',2,'DUD R5','Medium-wide shot inside the ice house. DUD stands on top of the stacked ice and shovels sawdust and straw over the blocks.')
s('and it works',1,'DUD 095','Medium shot. DUD stands in the open door of the ice house in bright green summer, arms folded, a wall of solid ice behind him, slightly pleased.')
s('in the early days of',5,'','Medium shot of a badly made wooden shed with sunlight coming through gaps in the planks, a small sad pile of melting ice blocks inside and a large puddle on the floor.')
s('with better ice houses',card='receipt',head='ICE LOST TO MELTING',lines=['EARLY DAYS:','TWO THIRDS','WYETH’S WAY:','UNDER 8%'])
s('the idea was much older',2,'DUD','Medium shot. DUD sits at a wooden desk at night reading a big old book by an oil lamp, one eyebrow raised.')
s('more than 2 000',1,'','Wide shot of an ancient Persian ice house in the desert: one very tall stepped cone-shaped dome of smooth tan mud brick beside a long mud-brick wall, hot pale sky, two small people in ancient Persian robes. Leave the upper left corner as plain sky.',label=('PERSIA','OVER 2,000 YEARS AGO'))
s('under tall domes',4,'107','DIAGRAM on a plain warm cream background: cutaway of the same tall mud-brick cone dome, thick walls, a deep pit below ground full of ice, orange arrows leaving through a small hole at the top. No labels.')
s('and remember that ship',same='004')
s('the man behind it',2,'R7','Medium shot. TUDOR stands with his arms folded on a Boston dock in winter beside a tall stack of ice blocks, chin up, very sure of himself.')
s('on his first big trip',1,'','Wide shot of a smaller two-masted wooden ship arriving at a hot green Caribbean island harbour around 1806, palm trees, colourful wooden houses. Leave the upper left corner as plain sky.',label=('1806','THE FIRST BIG TRIP'))
s('the newspapers laughed',2,'','Medium shot. Three gentlemen in top hats and early 1800s coats laugh loudly in a coffee house over an open newspaper. The newspaper shows only blurry grey lines, no readable writing.')
s('there was nowhere to store',1,'R7','Medium shot. TUDOR stands on a hot sunny dock with his hands on his head while a stack of ice blocks melts into a big puddle around his shoes.')
s('but he kept trying',2,'R7','Medium shot. TUDOR works late at a desk covered in drawings of ice houses and a small model ship, one candle burning low. Drawings only, no readable writing.')
s('and in the end he sold',same='003')

ch('The icebox and the ice man')
s('now there was only one',1,'','Wide shot of an American town street around 1900 in summer, a horse-drawn wooden ice wagon standing in front of brick and wooden houses. The wagon has no writing on it.')
s('your kitchen',2,'R6','Wide view of a homely American kitchen around 1900: cast-iron stove, wooden table, sink under a window and a wooden icebox against the wall. No people.')
s('they called it the icebox',5,'R6','Medium close shot of a handsome closed oak icebox that looks like a small cupboard, with several panelled doors and brass hinges and handles.')
s('inside it was lined',5,'R6','Medium close shot of the same oak icebox with all doors open: shiny zinc-lined compartments, one thick door edge showing cork packed inside.')
s('the ice always went',2,'DUD R6','Medium shot in the kitchen. DUD pushes a block of ice into the open top compartment of the oak icebox.')
s('cold air is heavy',4,'','DIAGRAM on a plain warm cream background: front cutaway of a wooden icebox, a block of ice in the top compartment, a milk bottle and meat below. Blue arrows sink down from the ice over the food. No labels.')
s('picks up their heat',4,'121','DIAGRAM on a plain warm cream background: the same front cutaway of the same wooden icebox. Blue arrows sink on one side, orange arrows rise on the other side back to the ice, making one full loop. No labels.')
s('around and around',2,'DUD R6','Close-up of DUD in front of the open icebox, head tilted, eyes looking in different directions, slightly dizzy, two small swirl lines over his beanie.')
s('but ice melts so',5,'R6','Close-up inside the zinc-lined top compartment of the icebox: a small shrunken block of ice, rounded and dripping.')
s('that was the ice man',1,'R8','Medium-wide shot. THE ICEMAN stands beside his horse-drawn wooden ice wagon in a sunny street around 1900, iron tongs over his shoulder. No writing on the wagon.')
s('you put a card',card='window',head='ICE',lines=['25','50','100'])
s('he grabbed the block',5,'R8','Close-up of strong hands closing big iron ice tongs around a clear block of ice on the back of a wooden wagon, ice chips and wet wood.')
s('threw it over',1,'R8','Medium shot. THE ICEMAN carries a big block of ice on his shoulder on a thick leather pad, holding it with iron tongs, water running down.')
s('and carried it into',2,'DUD R6 R8','Medium-wide shot in the kitchen. THE ICEMAN comes in through the back door with a block of ice on his shoulder while DUD holds the door open.')
s('on hot days children',1,'R8','Wide shot. Six happy children in clothes from around 1900 run down a sunny street toward the back of the horse-drawn ice wagon.')
s('hoping for a little',2,'','Close-up of a smiling girl from around 1900 with braids holding a small shining chip of ice in both hands, drops on her fingers.')
s('and under the icebox',5,'R6','Close-up at floor level: a wide metal pan under the oak icebox, nearly full of water, one drop falling into it.')
s('somebody had to empty',2,'DUD R6','Medium shot. DUD walks very carefully across the kitchen carrying a wide metal pan filled to the very edge with water.')
s('forget it and you',2,'DUD R6','Medium-wide shot. DUD mops the kitchen floor, standing in a large puddle that spreads from under the icebox, tired half-closed eyes.')

ch('The hum')
s('then a new sound',2,'','Wide view of a tidy American kitchen around 1930 with a white enamel refrigerator on short legs with a round cooling unit on top, checkered floor, morning light. No people. Keep the upper left corner simple.',label=('1930','A NEW SOUND'))
s('a soft steady hum',2,'DUD 135','Medium shot. DUD presses the side of his head against the door of the white 1930 refrigerator and listens, a few small vibration lines around the machine.')
s('in 1930 only about',card='receipt',head='HOMES WITH A FRIDGE',lines=['1930:','1 IN 10'])
s('just 20 years later',card='receipt',head='HOMES WITH A FRIDGE',lines=['1930:','1 IN 10','1950:','8 IN 10'])
s('and one day the ice',1,'116','Wide shot of the same kind of American town street, now around 1950, quiet and empty in early morning, a few parked rounded cars, one old horse drinking trough left by the kerb. No people, no wagon.')
s('but look closely',5,'','Medium shot of a plain modern refrigerator in a modern kitchen in evening light, seen straight from the front, door closed.')
s('a box with thick walls',4,'','DIAGRAM on a plain warm cream background: side cutaway of a modern refrigerator with thick walls full of tiny air bubbles, orange arrows stopping at the outside, milk and vegetables inside on cool pale blue shelves. No labels.')
s('bill would understand',2,'DUD 140','Full shot. DUD stands in the modern kitchen facing the modern refrigerator, hands behind his back, studying it.')
s('he d probably open',2,'DUD 140','Medium shot. DUD pulls open the door of the modern refrigerator, cold white light falls on him in the dim kitchen.')
s('feel the cold',5,'DUD','Close-up of DUD’s face lit by cold white refrigerator light, eyes closed and calm, light mist drifting past him.')
s('and ask you where',2,'DUD 140','Medium shot. DUD turns from the open modern refrigerator to look at the viewer and points inside it, one eyebrow raised.')
s('so tonight when you',5,'','Close view from inside a modern refrigerator looking out: a hand reaches in for a bottle of milk, dark kitchen behind.')
s('listen for that little',5,'140','Wide shot of the modern kitchen at night, dark and quiet, moonlight through the window, the refrigerator closed, one small light on it. No people.')
s('it s doing the work',same='026')
s('a hill',same='054')
s('a frozen lake',same='080')
s('and a very tired',6,'','Close-up of a tired brown work horse in harness in the snow, eyes half closed, frost on its mane, breath steaming.')
s('keeping food cold was',2,'DUD 140','Medium shot. DUD gently pushes the modern refrigerator door closed, the kitchen getting darker.')
s('keeping yourself warm',same='045')
s('and that s a story',3,'DUD','Wide shot at night. DUD sits wrapped in a thick patchwork quilt on the porch step of a snow-covered farmhouse, one small candle beside him, deep blue sky with stars, soft falling snow.')

R=[ # references to make first
('DUD','Your main character',1,'Redraw the attached character DUD exactly, with no changes. Full body, standing, facing the viewer, deadpan expression, centred on a plain warm cream background (#FEF7EE).'),
('R1','1850s farmhouse kitchen',2,'Wide view of an 1850s American farmhouse kitchen in summer: wooden table and benches, shelves with clay crocks, open window with green fields, plank floor, open stone hearth with no fire. Strictly 1850s: no tap, no sink, no pipes, no light switch, no glass light, nothing electric, nothing modern. No people.'),
('R2','Inside the spring house',2,'Wide view inside a small stone spring house: rough stone walls, a shallow channel of clear running water in the stone floor, clay crocks standing in the water, one wooden shelf, a small window, cool dim light. No people.'),
('R3','Inside the root cellar',2,'Wide view inside a root cellar: stone and earth walls, low log ceiling, wooden steps down from a door at the back, wooden bins of potatoes, cabbages and carrots in sand, one lantern. No people.'),
('R4','The frozen lake',6,'Wide view of a frozen lake in winter daylight with snowy pine hills, part of the ice cut into a grid, a dark open water channel, a wooden ramp on the shore. No people.'),
('R5','Inside the ice house',2,'Wide view inside a tall windowless wooden ice house, big ice blocks stacked like bricks, sawdust around them, one small high door letting in cold light. No people.'),
('R6','Kitchen around 1900',2,'Wide view of an American kitchen around 1900: cast-iron stove, wooden table, sink under a window, and a handsome oak icebox with brass handles against the wall. No people.'),
('R7','The Ice King, Frederick Tudor',2,'TUDOR, full body, standing, on a plain warm cream background (#FEF7EE).'),
('R8','The ice man',2,'THE ICEMAN, full body, standing, holding iron ice tongs, on a plain warm cream background (#FEF7EE).'),
]
# Shots that reuse another picture instead of a new one: shot -> (source image, centre x, centre y, zoom). x and y are 0-1.
# Zoom 1 shows the whole picture. Adjust the crop once the source picture exists.
REUSE={'005':('006',.5,.5,1),'012':('ref_R1',.16,.42,2.4),'014':('013',.50,.30,2.2),'027':('026',.5,.6,1.5),'032':('031',.5,.55,1.7),
'034':('ref_R2',.5,.5,1),'042':('040',.5,.5,1.6),'043':('039',.5,.5,1.5),'049':('048',.5,.75,1.8),'052':('048',.75,.5,1.7),'053':('047',.5,.5,1.3),
'059':('058',.5,.5,1.5),'063':('060',.5,.35,1.7),'065':('061',.5,.5,1.4),'067':('057',.5,.5,1.4),'069':('010',.49,.79,1.9),'073':('070',.5,.4,1.7),
'074':('080',.5,.5,1.3),'082':('081',.5,.65,1.7),'085':('077',.5,.3,1.9),'088':('089',.5,.5,1.5),'093':('010',.5,.5,1.25),
'098':('096',.5,.5,2),'099':('096',.5,.5,1),'101':('ref_R5',.5,.5,1),'103':('095',.5,.4,1.6),'108':('107',.5,.45,1.6),'114':('110',.5,.35,1.6),
'117':('ref_R6',.5,.5,1),'118':('ref_R6',.5,.5,1.6),'122':('121',.5,.5,1.25),'123':('120',.5,.35,1.6),'124':('090',.5,.5,1.3),
'127':('128',.5,.35,1.8),'129':('128',.5,.5,1.2),'133':('134',.5,.35,1.5),'142':('140',.5,.5,1),'144':('143',.5,.35,1.8),
'146':('056',.5,.5,1.3),'147':('140',.5,.5,1.3),'151':('078',.5,.4,1.8),'152':('143',.5,.5,1.15)}
# Pictures that stand in for a separate reference image
SWAP={'R4':'071','R7':'110','R8':'125'};R=[r for r in R if r[0] not in SWAP]
import importlib.util
_sp=importlib.util.spec_from_file_location('base',os.path.join(H,'..','shots_cold_open.py'));_b=importlib.util.module_from_spec(_sp);_sp.loader.exec_module(_b)
# Tested wording: the older STYLE text gave painted, realistic backgrounds in Canva; this one matched the reference.
STYLE=('Draw a new frame for the SAME animated cartoon as the attached STYLE image, by the same artist, in the same ink-and-flat-colour technique, background included. '
'Every object, including trees, bushes, fences, grass clumps, clouds and wall boards, has a clean, smooth, continuous dark ink outline. Inside the outlines use flat cartoon colour with only one simple shadow tone. '
'Wood grain is a few thin clean drawn lines, not texture. Muted, warm, slightly greyed colours. NOT painterly, NOT realistic, no photo texture, no brush strokes, no scratchy weathered surfaces, no soft blur, no light gradients. '
'Copy only the drawing technique of the STYLE image, not its objects or layout. 16:9 landscape. Nothing that did not exist in the period shown. No text, letters, numbers, logos, watermark or border.')
eyes='a simple round face, small solid black dot eyes'
WHO={'DUD':'DUD is exactly the stick figure in the attached DUD image: large round off-white head at a slight 3/4 angle, small black oval eyes with flat tired lids, thin straight eyebrows, short thin line mouth, no nose, no ears, jagged dark-brown hair, mustard-brown ribbed beanie with a grey-teal pompom and one burnt matchstick in the cuff, short grey-teal scarf. Body, arms and legs are single thin black lines. Exactly two arms and two legs. Hands are solid black circles, feet are small black ovals. No torso, no clothes.',
'THE GRANDMOTHER':f'THE GRANDMOTHER is a small old farm woman with {eyes}, grey hair in a bun, round glasses, a long dark-blue dress and a white apron, fully drawn clothed body.',
'THE ICE CREW':f'THE ICE CREW are 1850s workers with {eyes}, fully drawn bodies, thick dark wool coats, flat caps, mittens and heavy boots.',
'TUDOR':f'TUDOR is a slim gentleman of the early 1800s with {eyes}, wavy brown hair, side whiskers, a dark-green tailcoat, a high white collar and cravat, fully drawn clothed body, proud expression.',
'THE ICEMAN':f'THE ICEMAN is a big strong delivery man from around 1900 with {eyes}, a thick moustache, a flat cap, rolled-up shirt sleeves, suspenders, a leather pad on one shoulder, fully drawn clothed body.'}
SNAME={1:'outdoor day',2:'people indoors',3:'night snow',4:'diagram',5:'object close-up',6:'snow day'}
def prompt(x):
    who=[v for k,v in WHO.items() if re.search(r'\b'+k+r'\b',x)]
    return ' '.join(['SCENE: '+x]+(['CHARACTERS: '+' '.join(who)] if who else [])+['STYLE: '+STYLE])
LEAD=0.11; FPS=30; TAIL=4.3
def timeline():
    W=json.load(open(H+'/audio/words.json'));tok=[]
    for i,w in enumerate(W):
        for t in re.sub(r"[^a-z0-9]+",' ',re.sub(r'(?<=\d),(?=\d)','',w['w'].lower())).split(): tok.append((t,i))
    p=0;ix=[]
    for n,x in enumerate(S,1):
        a=x['a'].split();j=next((k for k in range(p,len(tok)) if [t for t,_ in tok[k:k+len(a)]]==a),None)
        assert j is not None,(n,x['a'],' '.join(t for t,_ in tok[p:p+15]));ix.append(tok[j][1]);p=j+1
    end=round((W[-1]['e']+TAIL)*FPS);f=[0]+[max(0,round((W[i]['s']-LEAD)*FPS)) for i in ix[1:]]+[end]
    for n,x in enumerate(S):
        x.update(id=f'{n+1:03d}',f0=f[n],f1=f[n+1],t=f[n]/FPS,d=(f[n+1]-f[n])/FPS,text=''.join(w['w'] for w in W[ix[n]:(ix[n+1] if n+1<len(S) else None)]).strip())
    for x in S:
        x['refs']=[SWAP.get(r,r) for r in x['refs'] if SWAP.get(r,r)!=x['id']]
        if x['id'] in REUSE: x.update(was=x['scene'],scene=None,same=REUSE[x['id']][0],crop=REUSE[x['id']][1:])
    by={x['id']:x for x in S}
    for x in S: # a reuse of a reuse points at the original picture
        while x.get('same') in by and by[x['same']].get('same'): y=by[x['same']];x.update(same=y['same'],crop=x.get('crop') or y.get('crop') or (.5,.5,1))
    for x in S: # a reused picture must be one that gets made
        if x.get('same') and not x['same'].startswith('ref_'): assert by[x['same']]['scene'],(x['id'],x['same'])
        for r in x['refs'] if x['scene'] else []: assert not r.isdigit() or by[r]['scene'],(x['id'],r)
    assert ix[0]==0
    return S
if __name__=='__main__':
    import numpy as np
    T=timeline();d=np.array([x['d'] for x in T]);by={x['id']:x for x in T}
    print(len(T),'shots; unique images',sum(1 for x in T if x['scene']),'cards',sum(1 for x in T if x.get('card')),'reused',sum(1 for x in T if x.get('same')),'refs',len(R))
    print('mean %.2f median %.2f min %.2f max %.2f total %.1f'%(d.mean(),np.median(d),d.min(),d.max(),T[-1]['f1']/FPS))
    print('long',[(x['id'],round(x['d'],1),x['text'][:70]) for x in T if x['d']>5.8]);print('short',[(x['id'],round(x['d'],2),x['text']) for x in T if x['d']<.8])
    for x in T:
        if x.get('same'): print(x['id'],x['text'],'->',x['same'])
        for r in x['refs']:
            if r.isdigit() and x['scene']: print(x['id'],'uses',r,by[r]['scene'][:70])
