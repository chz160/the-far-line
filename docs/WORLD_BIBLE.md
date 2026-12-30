# World bible

First draft. Every name and detail here is a proposal and can change. This page is the index.

- [SPINE.md](world/SPINE.md): the canon. It wins any argument about facts
- [TONE.md](TONE.md): violence, death, humour and homage. It wins any argument about tone
- [NATIONS.md](world/NATIONS.md): the Orrimay, the Tolvat and the Hessik, who own most of the ground. Canon, second only to the spine
- [STORY.md](world/STORY.md): the main story, its cast, guns and outlaw bosses
- Regions: [Mudwater Hills](world/mudwater-hills.md), [Big Grass](world/big-grass.md), [The Bonelight](world/the-bonelight.md), [La Frontera](world/la-frontera.md), [White Pass](world/white-pass.md), [Dry Gulch](world/dry-gulch.md), [The Hollow](world/the-hollow.md), [The Far Line](world/the-far-line.md), [The Territory](world/the-territory.md)

The region pages are written by `python3 tools/world.py render` from `world/data/`. Edit the data, not the pages.

## The rule

Things last only as long as people tell stories about them.

- **Towns** fade when nobody visits, and return when somebody cares.
- **Fame** is power. A legend is hard to forget, and as easy to kill as anyone.
- **Graves** matter, because an epitaph keeps someone from vanishing.
- **Themes** grow as a character's story spreads.
- **The Far Line** is where forgotten things go.

## Killing and dying

This is a violent world, and people die in it all the time: outlaws, marshals, bystanders and horses. They stay dead. Somebody digs the hole, tells the widow and pays for the stone. The law can be bought, and the Railway's line agents shoot people who are in the way of the track. The Counties War ended twenty-four years ago, and every region still has its graves.

Being dead is not the same as being forgotten. A dead man who is talked about is still somebody. The player is the one exception to staying dead, and nobody can explain it. [TONE.md](TONE.md) has the rules, and [research/death.md](research/death.md) says how it plays.

## The shape of the world

The Territory sits in the middle. The railroad loops around it, and other players can't shoot you on the loop unless you agreed to the fight, or carry a named gun. So every shortcut is a gamble. The Far Line is the one track that runs on past the edge of the map. Mesas and mountains should be visible hours before you reach them.

Working size is about 3,000 by 2,000 tiles: 15 minutes to run across at RuneScape's speed.

## How a town fades

| Stage | What you see |
|---|---|
| Thriving | Full saloon, shops, a railroad stop |
| Quiet | Closed shutters, fewer goods |
| Dilapidated | Sagging roofs, squatters, outlaws moving in |
| Ruin | Walls and chimneys, new secrets exposed |
| Gone | Only the Keepers' buildings remain |

Every town has two or three **Keepers** who never leave and who remember everyone who helped. A town can be revived from any stage, and comes back shaped by whoever rebuilt it. Mudwater is the main hub and never falls below Quiet.

## Native nations

Three nations own most of the ground this game is played on. The loop is a tenant, and most people on it have forgotten. Government, law, quarrels, dress, music and people are in [NATIONS.md](world/NATIONS.md).

| | Orrimay | Tolvat | Hessik |
|---|---|---|---|
| Country | The rivers: the Umber valley floor, the Bonelight, the Hollow, the banks in La Frontera | The dry middle: the Territory, the west of Big Grass, Dry Gulch, the canyon rim | The high ground: White Pass and the ridges above Mudwater |
| Seat, off the map | Ossimer, 8,000 people | Steddar, 6,000 | Hask in summer, above Coldwater in winter |
| Law | Water and sixty paces of bank cannot be sold | Every road needs a name, a purpose, two ends and a last day | Anyone cold is let in. Digging needs every house on the slope |
| Quarrel at home | Should the river come back? | Should the grass be let? | Is mine money clean? |
| You meet first | Illiam Soray, reporter, Mudwater | Kettrin Stavo, lease clerk, Truce | Hasken Itha, royalty inspector, Assay |

They hold the Far Line in common and call it the Autumn Ground. Their law stops the Railway in Act 3.

## Places

| Per region | Count | All nine | Status |
|---|---|---|---|
| Towns | 3 | 27 | Done |
| Landmarks | 6 | 54 | Done |
| Stops | 40 | 360 | Done |
| Secrets | 15 | 135 | Done |
| **Total** | **64** | **576** | Done |

Each region also has 10 tall tales, 90 in all. Done means drafted and checked by `python3 tools/world.py check`. It does not mean approved.

Towns and landmarks are listed below. Stops, secrets and tales are on the region pages.

## Rare visitors

They come without warning and are never needed.

| Visitor | What they do |
|---|---|
| **The Devil** | Courteous. Always loses the first hand |
| **The Photographer** | Takes pictures that show who is missing |
| **The Salesman** | Sells things you have already lost |
| **The Horse With No Rider** | Turns up saddled, and knows the way |
| **The Boy With the Wet Posters** | Pastes up notices for things that have not happened yet |

## 1. Mudwater Hills

Full text: [mudwater-hills.md](world/mudwater-hills.md)

A mining boom run by crooks. Everyone starts here, everyone owes somebody, and some of them are killed for it.

- **Look:** Wet timber, lamplight, ochre mud
- **Sound:** Saloon piano, hammers, a slack banjo
- **Work:** Panning, mining, gunsmithing, cards
- **Danger:** Claim jumpers, cave-ins, bad debts, and the man who collects them
- **The forgetting:** New arrivals can't remember which town they left.

| Town | What it is | Keepers |
|---|---|---|
| **Mudwater** | Main hub and railhead market. Never fades below Quiet. | Odessa Pike, saloon-keeper, and supplier to both sides of every feud; Mr. Lull, undertaker, who will not paint a name until he can spell it |
| **Last Pan** | A played-out gold camp that insists the next vein is close. | Hob Tansy, miner, still digging; June Tansy, shovel-seller, and his wife |
| **Assay** | A tidy company town where every scale is slightly wrong. | Clerk Whitlow, weights clerk, who keeps two ledgers; Ephraim Stroud, night watchman, seen by nobody in daylight |

| Landmark | What you see | The question | Connects to |
|---|---|---|---|
| **The Leaning Headframe** | A mine tower tilted over the valley | What is it leaning away from? | The Bottomless Claim, Last Pan, Harrow |
| **The Bottomless Claim** | A shaft with no sound of landing | Who keeps lowering lamps into it? | Harrow, Last Pan, The Leaning Headframe, The Far Line |
| **Gallows Bridge** | A bridge the town built from its own scaffold, the day it swore off hanging | Whose names are cut into the planks? | Mudwater, Assay, Gallows Ferry |
| **The Stuck Dredge** | A river machine sunk to its roof | Why does it still turn at night? | Assay, The Quiet Engine |
| **Paymaster's Rock** | A boulder split by dynamite | Where did the payroll go? | Assay, No Name, Truce, The Counting House |
| **The Key Oak** | A tree hung with hundreds of keys | Which doors do they open? | Harrow, Last Pan, Lastly, The Hush |

## 2. Big Grass

Full text: [big-grass.md](world/big-grass.md)

Open range, long days, and old grudges over water with graves on both sides. The Line War killed thirty-four people in nineteen days.

- **Look:** Yellow-green grass under an enormous sky
- **Sound:** Harmonica, hooves, slow strings
- **Work:** Cattle drives, ranching, horse breeding
- **Danger:** Stampedes, hired guns, grass fires, a rope from the Drovers' Table
- **The forgetting:** Herds follow trails to towns that are no longer there.

| Town | What it is | Keepers |
|---|---|---|
| **Halter** | The cattle market, where the auction never quite stops. | Bess Corrigan, auctioneer; Old Hames, liveryman, who can name any horse |
| **Halfwater Junction** | Two rail lines, one well and two families who both own it. | Abel Marsh, well-keeper for the Marsh side; Ruth Dunn, well-keeper for the Dunn side; Pim, signal boy, who never seems to age |
| **Fencepost** | The last town before the wire ends. | Ansel Reed, fence-mender; Staple, Ansel's dog |

| Landmark | What you see | The question | Connects to |
|---|---|---|---|
| **The Bone Corral** | A pen built from cattle ribs | What was it built to hold? | Fencepost, The Drovers' Table, The Count Of Ribs |
| **Lonesome Windmill** | A windmill turning with no wind | What is it pumping? | Halfwater Junction, Thunder Hollow, Church Without a Town |
| **The Long Table** | A dinner table set for forty in open grass | Who is late? | Coldwater, The Lost Tunnel, The Fortieth Plate |
| **Thunder Hollow** | A dip where hoofbeats echo from nowhere | Which herd is it? | Halter, The Warning Road, Lonesome Windmill |
| **The Burnt Mile** | A black strip where nothing regrows | Who lit it? | Church Without a Town, The Drovers' Table, Where Both Fires Met |
| **Church Without a Town** | A white chapel, alone | Where did its town go? | Saint Nobody, The Quiet Engine, The Burnt Mile, Main story |

## 3. The Bonelight

Full text: [the-bonelight.md](world/the-bonelight.md)

Heat, silence and close-ups. Three people want the same grave, and there is room in it.

- **Look:** Bone white, burnt orange, hard blue shadow
- **Sound:** Whistle, bell, twanging guitar, wordless voice
- **Work:** Bounties, treasure hunting, duelling
- **Danger:** Thirst, dust storms, better shots than you, a hanging at noon
- **The forgetting:** Epitaphs here wear away overnight if nobody reads them.

| Town | What it is | Keepers |
|---|---|---|
| **San Perdido** | A bounty town of white walls and closed shutters. | Inés Carrizo, bell-ringer; Brother Tomás, priest, who hears confessions and is said to sell them |
| **Mercy** | A well, a hotel and a judge who has never once been appealed. | Judge Amity Crane; Dell, clerk of the hotel, who recalls every guest |
| **Two Graves** | A crossroads named for a promise. | Sexton Vale, who tends the great graveyard; Hester Monk, the widow, waiting on the second grave |

| Landmark | What you see | The question | Connects to |
|---|---|---|---|
| **The Round Yard** | A sunken stone floor with thousands of graves running out from it like spokes | Whose names are they? | Two Graves, Lastly, Harrow |
| **The Stranded Riverboat** | A paddle steamer in dry sand | Where did the river go? | Two Graves, Gallows Ferry, The Drowned Church |
| **The Hand** | A mesa like an open palm | What was it holding? | Mercy, The Far Line, The Big Boot |
| **The Witness Tree** | One dead tree, visible for miles, with initials cut in the bark | Who swore an oath here, and broke it? | Mercy, San Perdido |
| **The Unfinished Mission** | An arch with no church behind it | Who stopped building? | San Perdido, Mercy, Dos Campanas, The Meridian & Far Railway |
| **Mirror Flats** | Salt so bright it reflects riders who aren't there | Are they ahead of you or behind? | Two Graves, Wreck of the Noon Express, Lastly, The Quiet Engine, No Name |

## 4. La Frontera

Full text: [la-frontera.md](world/la-frontera.md)

Revolution, music, and trains that two armies stop to count. One side shoots people for order. The other buries them for land.

- **Look:** Rose, turquoise, whitewash and gun smoke
- **Sound:** Trumpet, nylon guitar, marching drums
- **Work:** Train work, smuggling, festivals, politics
- **Danger:** Soldiers, rebels, the wrong colour on the wrong day, and a wall
- **The forgetting:** A revolution is lost when people forget why it began.

| Town | What it is | Keepers |
|---|---|---|
| **Santa Ceniza** | The capital, repainted by whichever side holds it. | Colonel Paz Arriaga, retired from both armies, now in charge of the plaza benches; Guadalupe Arce, called Lupe, wall painter, employed by every government so far |
| **Dos Campanas** | Two bell towers that disagree about the time. | Mateo, bell-keeper of the lower tower; Marisol, bell-keeper of the upper tower and his twin; Evaristo Luna, clockmaker, who has given up |
| **El Descanso** | A rail stop famous for its food and its ambushes. | Doña Remedios, the cook nobody dares rob; Jesús Montiel, called Chuy, the stationmaster |

| Landmark | What you see | The question | Connects to |
|---|---|---|---|
| **The Armoured Engine** | A war train rusted to its rails | Who keeps the boiler warm? | El Descanso, Wreck of the Noon Express, The Meridian & Far Railway |
| **Wall of Names** | A long wall of painted names | Who paints over them? | Santa Ceniza, Cornelius Thrale, The Long Memory, Gallows Bridge |
| **The Drowned Church** | A steeple rising from a reservoir | Why does the bell still ring? | Dos Campanas, Gallows Ferry, The Stranded Riverboat |
| **Cannon Orchard** | Fruit trees grown through old guns | What battle was this? | Santa Ceniza, The Armoured Engine, Halter |
| **The Dance Floor** | A tiled floor on a hilltop, no house around it | Who comes at midsummer? | El Descanso, The Long Table, The Horse With No Rider |
| **Smuggler's Stair** | Steps cut into a canyon wall | Where do they go below the river? | The Territory, Truce, The Stranded Riverboat, The Unlisted |

## 5. White Pass

Full text: [white-pass.md](world/white-pass.md)

Snowbound and mean. Warmth is worth more than gold, and people have been killed for a coat.

- **Look:** White, blue-black, one red scarf
- **Sound:** Low strings, wind, a music box
- **Work:** Trapping, guiding, keeping fires lit
- **Danger:** Cold, wolves, whoever you're snowed in with
- **The forgetting:** People found frozen here have no names in any record.

| Town | What it is | Keepers |
|---|---|---|
| **Coldwater** | The last rail stop below the pass. | Marta Voss, who runs the stage line; Eben, who feeds the station stove |
| **Widow's Rest** | A lodge where six guests have each said they are leaving tomorrow. | The Widow Hale, owner of the lodge, first name Augusta; The cook, who gives a different name each winter; this winter it is Barnaby |
| **High Lantern** | A signal station above the clouds. | Isak Thorne, lamp-keeper; Wren, who logs every light seen |

| Landmark | What you see | The question | Connects to |
|---|---|---|---|
| **The Frozen Coach** | A stagecoach sealed in ice | Why is one seat empty? | Widow's Rest, Avalanche Bell, The Horse With No Rider |
| **Avalanche Bell** | A bell nobody may ring | Who rang it last? | High Lantern, The Frozen Coach, The Quiet Engine |
| **The Black Lake** | Water that never freezes | What is warm down there? | The Far Line, The Bottomless Claim, Trapper's Cathedral |
| **Trapper's Cathedral** | A cave hung with a thousand antlers | Who was he praying to? | The Hollow, Saint Nobody, The Black Lake |
| **Red Scarf Marker** | A scarf on a pole, always bright | Who replaces it? | Coldwater, Cornelius Thrale, Widow's Rest |
| **The Lost Tunnel** | A rail tunnel with one entrance | Where does it come out? | Terminus, The Quiet Engine, Dead Man's Telegraph, Coldwater |

## 6. Dry Gulch

Full text: [dry-gulch.md](world/dry-gulch.md)

The comic country. Animals talk, bandits keep appointments, and somebody is stealing the punchlines. A man was shot dead here in the middle of a sketch, and the house laughed.

- **Look:** Sun-bleached toy colours
- **Sound:** Kazoo, jug band, slide whistle
- **Work:** Odd jobs, show business, terrible heists
- **Danger:** Embarrassment. Then the bullets, which the crowd takes for part of the act
- **The forgetting:** It is funny until you notice who has stopped appearing in the jokes.

| Town | What it is | Keepers |
|---|---|---|
| **Dry Gulch** | A theatre with a town attached, run by crows, badgers and one very tired mule. | Clementine, a mule, manager and lead comic of the Combined Players; Deputy Biscuit, a prairie dog, the whole of the law in Dry Gulch |
| **Slowly** | A settlement on the back of something that takes a year to cross the valley. | Gramma Oakum, a badger who steers; Posy Tibbet, a hen who sells maps that go out of date |
| **Plumb Broke** | A bank town with no money. | Mr. Tuttle, a pack rat and president of the First and Only Bank, round, sandy and big-eared, in a cardigan; Dot Harkin, a possum, the bank's staff robber |

| Landmark | What you see | The question | Connects to |
|---|---|---|---|
| **The Big Boot** | A boot the size of a barn | Who is missing one? | The Hand, Slowly, Bootlace Bridge |
| **Echo Post Office** | Letters delivered by shouting | Why do some answers come first? | Slowly, Shout School, Dead Letter Ravine, San Perdido |
| **The Worst Hideout** | A gang's den with a sign outside | Who keeps leaving them real gold? | Plumb Broke, Getaway Hire, Ripe Safes |
| **Tumbleweed Pound** | A jail for tumbleweeds | What did they do? | Dry Gulch, Lids, Witness Weed |
| **The Prop Yard** | Painted scenery standing in open desert | Why does one door open? | The Sunken Stage, Moonrise Winch, Dry Gulch |
| **Punchline Rock** | A cliff carved with a joke, half worn away | How did it end? | The Far Line, The First Signpost, Heckler's Ledge |

## 7. The Hollow

Full text: [the-hollow.md](world/the-hollow.md)

Swamp and pinewood where the dead keep their appointments. Most of them died badly, of water, fever or a rope.

- **Look:** Bruise purple, moss green, lantern yellow
- **Sound:** Fiddle, bowed saw, distant choir
- **Work:** Hexes, healing, ghost hunting, ferrying
- **Danger:** Revenants that strangle and drown, bargains, ambushes at the fords, the thing under the water
- **The forgetting:** The dead here are not at rest. They are being held on to.

| Town | What it is | Keepers |
|---|---|---|
| **Gallows Ferry** | A river crossing that takes the living one way and the dead the other. | Mother Quill, ferrywoman; Silas, deckhand, drowned twice |
| **Saint Nobody** | A parish whose saint has no name. | Father Orrin, priest; The Choir of Three, Rhoda Yarrow, Ulric Penn and Little Bea Holt, heard as thirty |
| **Candlewick** | A town that must never go dark. | Nettie Bright, candlemaker; Jory, the boy who counts the flames |

| Landmark | What you see | The question | Connects to |
|---|---|---|---|
| **The Devil's Card Table** | A poker table in a clearing | What did the last winner lose? | The Devil, The Low Pair Bridge, Gallows Ferry |
| **Upside-Down House** | A house hanging from its own roots | Who is still home? | Candlewick |
| **The Warning Road** | Hoofprints that fill with water | What order are they still following? | Thunder Hollow, Saint Nobody, The Muster Stump |
| **The Talking Well** | It answers in the voices of people you've met | Is it remembering, or listening? | Saint Nobody, Echo Post Office |
| **Hangman's Garden** | White flowers grown over a pulled-down scaffold | Who tends it, and for whom? | Gallows Bridge, Gallows Ferry, The Long Memory |
| **The Sunken Stage** | A flooded opera house | Who is the audience? | The Prop Yard, Dry Gulch, The Tellers |

## 8. The Far Line

Full text: [the-far-line.md](world/the-far-line.md)

The railroad runs on past the map, to where forgotten things go. Three nations were already using the ground, and some of them were killed for it.

- **Look:** Faded ink, blank paper, one red signal
- **Sound:** Every other region's theme, missing notes
- **Work:** Salvaging the forgotten, writing things back
- **Danger:** Losing your name and your theme, the white wind, a locomotive nobody hears, and a Railway constable who has killed eight
- **The forgetting:** This is where the forgetting comes from.

| Town | What it is | Keepers |
|---|---|---|
| **Terminus** | A station with a departures board and no arrivals. | The Stationmaster, who runs the platform and keeps every ticket ever issued, except yours; Pim, signalman, an old man here and a boy at Halfwater Junction |
| **Erstwhile** | A town assembled from pieces of vanished ones. | Mrs. Before, street-keeper, who remembers streets that never existed as well as the ones that did; Tobiah Nesbit, a tailor who mends signs, with thread where the paint has gone |
| **Hearsay** | A camp that exists only while someone is talking. | Cobb, an old liar who takes the night shift; Finch, an old liar who takes the day shift |

| Landmark | What you see | The question | Connects to |
|---|---|---|---|
| **The Unlaid Track** | Rails that appear just ahead of the train | Who is laying them? | The Quiet Engine, The Lost Tunnel, The Meridian & Far Railway, Tea Tin Halt |
| **The Lost Property Office** | Shelves of everything players have lost | What is yours doing here? | Terminus, Adeline, Harrow, The Key Oak, The Salesman |
| **The White Prairie** | Land with no detail drawn in | What happens if you name it? | The First Signpost, The Stake That Stopped, Pencil Creek, Mirror Flats |
| **The Quiet Engine** | A locomotive that makes no sound, and leaves none | What does it carry? | Cornelius Thrale, The Unlaid Track, Harrow, The Red Signal, The Shortcut |
| **Graveyard of Songs** | Instruments standing in rows | Which one is yours? | Bandstand for Twelve, The Tellers, The Round Yard, The Sunken Stage |
| **The First Signpost** | A sign reading only HERE | Who put it up? | The White Prairie, The Paint Shed, Main story |

## 9. The Territory

Full text: [the-territory.md](world/the-territory.md)

No law for visitors, the best loot, and the short way to everywhere. There is usually a body in the first mile.

- **Look:** Black, blood red, white dust
- **Sound:** Silence, then somebody's theme
- **Work:** Robbery, smuggling, guarding, running
- **Danger:** Other players, who can kill you for what you carry. Toll gangs, who do it for a living
- **The forgetting:** Nobody keeps records here, so it changes the fastest.

| Town | What it is | Keepers |
|---|---|---|
| **No Name** | An outlaw camp that moves every few days. | Civil Ivy, head of the camp, who sets the only rule; The Cook, camp cook, who has never been asked |
| **Truce** | A single street where guns are checked at the gate. | Halloran, gatekeeper, who holds the guns; Leander Moss, barber, who knows who is wanted |
| **Lastly** | A town mostly gone already, and proud of it. | Birdie Lux, hotelier; Wendell Kwan, gravedigger, who is behind on work |

| Landmark | What you see | The question | Connects to |
|---|---|---|---|
| **The Shortcut** | A canyon that halves any journey | Why does nobody say what is in the middle? | Harrow, Truce, San Perdido, Turnback Post |
| **Wreck of the Noon Express** | A derailed train, still being looted | What was in the sealed car? | Lastly, The Meridian & Far Railway, Mirror Flats, Terminus |
| **Buzzard Court** | Stone seats around a pit | Who judges outlaws? | Mercy, The Counting House, Verdict Soup, Wanted Wall |
| **The Counting House** | A bank with its vault blown open | Why is the door still locked? | Paymaster's Rock, No Name, Unclaimed Siding, The Assay Company |
| **Wanted Wall** | A cliff covered in posters | Which is the oldest? | Harrow, Truce, Last Pan, Mercy |
| **Dead Man's Telegraph** | A line cut at both ends | Who keeps sending? | The Lost Tunnel, The Humming Wire, Pole Forty-Two, Stitt's Line Shack |

## Threads that cross regions

- **Pim** is a boy at Halfwater Junction and an old man at Terminus.
- **The Hand** and **The Big Boot** suggest something enormous once walked here.
- **The missing river** links the Stranded Riverboat, the Drowned Church and Gallows Ferry.
- **The landlords** are everywhere. Mudwater rents its street from the Orrimay, Assay digs on a Hessik lease, and the Territory, Harrow's lot included, is Tolvat.
- **The two stages**, the Prop Yard and the Sunken Stage, are the same theatre.
- **The Lost Tunnel** enters at White Pass and comes out at Terminus. Of its crew of forty-two, twenty-two were found dead on the road, nineteen reached Terminus, and the foreman feeds the stove in Coldwater.
- **The payroll** never got to Paymaster's Rock. The paymaster swapped it for lead at Assay and put the money in the Counting House. The bank's cleaner carried it out under dirty water, and what is left is in a flour barrel in No Name. The outlaws hanged the night guard for it, and he had not taken it.
- **The Counties War** left something everywhere: numbered boards at Camp Sorrel in Big Grass, trenches in the Territory, brown coats in back rooms, and people who were bound to land and walked off it.
- **The brown gold**, the losing side's last payroll, is somewhere in the Territory. Everybody has a map.
- **The line agents** kill for the Railway, and the company books it as clearance. They have worked in most regions.
