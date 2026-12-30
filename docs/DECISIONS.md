# Decisions

## Decided by the owner

| # | Decision |
|---|---|
| D61 | It is a browser game, for PC and phone. Not an installed, Steam or console game. The owner chose this; no comparison was researched |
| D62 | The world is very violent. People and animals die, with blood and bodies. Nothing is softened, and the game doesn't say who was right. [TONE](TONE.md) |
| D63 | It is made for adults who enjoyed older MMOs and love hard westerns. 16 and 17-year-olds are welcome and get the same world |
| D64 | Homage to the films, books and games we love is welcome when a fan can see it and it is still ours. Copying isn't. This replaces the old list of banned images |
| D65 | Mechanics come first. Luck running out (grit) stays, as one mechanic of a fight among others. A long fight can end in a short, sudden, film-like death |
| D73 | There are six named guns, and one of each on the whole server. Whoever carries one can be attacked by anybody, anywhere, and it is no crime. The Territory's losses go with them. It can't be banked. When the carrier is killed it stays on the body until somebody takes it. Nobody holds more than two. If the owner stays away from the game for 14 days, it is stolen and turns up on an outlaw. [STORY](world/STORY.md#the-six-named-guns) |
| D74 | We have no lawyer, and nothing waits for one. We read the laws that apply, follow them, and decide the rest ourselves. [legal](research/legal.md) |
| D38 | We write everything ourselves, including the Native nations, La Frontera and San Perdido. No content waits for anybody. We research well and do our best. What to do and avoid is in [SPINE](world/SPINE.md) |

**Working defaults** let work go on. They hold until the owner changes them. Reasons, sources and numbers are in [research](research/). What only the owner can do has a `needs-owner` issue.

## Working defaults

### Running the game
| # | Decision | Why |
|---|---|---|
| D1 | Browser game on Cloudflare: one Worker for files and API, one Durable Object per zone copy, one **Bank** object for all money and items, one object per character, D1 for accounts | One vendor, empty zones cost nothing, and one owner for items makes duplication far harder. [server](research/server.md), [data](research/data.md) |
| D2 | Rules are plain TypeScript with a thin Cloudflare layer, and run headless | A rented server stays possible, and tests and simulated players need it |
| D3 | 600 ms world tick; 100 ms step for standoffs only; every tap gets a visible answer within 100 ms | [design](research/design.md) |
| D4 | The Bank writes a double-entry ledger in the same transaction, copied outside every minute. Every item move has an ID and is safe to repeat | [data](research/data.md) |
| D5 | Emergency switches inside the Bank: trade, market, shops, new money, all writes | |
| D6 | Any disconnection is normal: back within 60 seconds, with nothing lost or copied. In the Territory the character stays in the world for those 60 seconds and can be killed, and the gate says so. Deploys and server restarts count as a disconnection too, but then nobody can be hurt until they are back or the 60 seconds are over | |
| D7 | All servers in one region. The Bank can't be moved later | |
| D8 | Player cap with a waiting line, spending alerts first, hard limits far above | Hard limits stop saving. [ops](research/ops.md) |

### On the phone
| # | Decision | Why |
|---|---|---|
| D9 | Three.js on WebGL2, exact version pinned; no WebGPU in v1 | [client](research/client.md) |
| D10 | Portrait first, landscape fully supported; standoff is a widescreen strip in portrait | One hand, and chat |
| D11 | iOS 16.4+ and Chrome 111+ | |
| D12 | 6 MB to walk in the first town, build fails at 8 MB. 1.5 MB of that is sound | |
| D13 | Benchmark of 60 dressed, moving people passes on real phones before any content is made | |
| D14 | Interface in plain HTML and CSS, usable with a keyboard and screen reader, chat included | US accessibility law, and it is right |

### Rules of play
| # | Decision | Why |
|---|---|---|
| D15 | A standoff is decided by the last target the server confirmed before the draw. No reaction speed | Fair whatever the phone or connection |
| D16 | Shots go one at a time in a hidden random order. Equal 70% hit chance. A survivor who was aimed at, and killed none of the players aiming at them, gets 25% less. A second draw happens only if two or three are still standing. At most two draws: usually under 45 seconds, never over 50, counted to the last shot. The finishing scene comes on top | Without the reward, choosing a target doesn't matter. [design](research/design.md) |
| D17 | Ranked standoffs are free to enter and pay only fame. No stakes in v1. A named gun is the exception everywhere: whoever is shot with one on them loses it, here too (D73). Friends can share only unranked ones | Friends could collude, and staking money may count as gambling |
| D18 | Emptying a gun beforehand happens only in story and unranked play | Ranked must be fair |
| D19 | A player who is killed is dead to the world: a body, the killer's name, a line in the paper. Later they walk back in, and nobody can explain it. They lose time, and in the Territory can lose the goods and money they carried. Skills, story, worn gear, story guns and banked goods are safe. The six named guns are not (D73). Their own horse, ridden into the Territory, can be killed, and the gate says so. The first trip uses a lent kit. No permanent death for players in version 1 | Decided by the owner. Four options are compared in [death](research/death.md) |
| D20 | Bounties that players post come only from posted money, pay at most 20% of value destroyed, priced from a fixed table | Never by market price: that has been farmed before. Computer bounties pay a fixed wage from a listed source |
| D21 | 2% market fee, destroyed | |
| D22 | Computer drifters are clearly labelled, fill empty seats and never enter rankings | |
| D23 | Epitaphs come from templates. Newspaper pieces written by players are held for review before they appear. Automatic lines, such as a killing, are not | |

### People and law
| # | Decision | Why |
|---|---|---|
| D24 | 16 and over. Under 18: free text only with mutual friends, card tables off, profile private | [legal](research/legal.md) |
| D25 | Opens in the United States first, then country by country. New York stays closed, tests included, until we have an age check that its Safe by Design Act accepts | That law doesn't accept a typed birthday, even for adults. [legal](research/legal.md) |
| D26 | Text only: no player images, links, uploads or voice | |
| D27 | Card games use game money that can't be bought, sold or cashed out, and are for 18+ | |
| D28 | Guests play at once, after one question about their age and with no other form. They need an email or passkey before trade, market or free chat | |
| D29 | Report, block, remove, appeal and a chat off-switch exist before free chat does. Free text between strangers stays closed for everybody, adults too, until the child safety steps are written and rehearsed and we are registered to file reports, because the law asks for that (#1178, #1179) | |

### Sound and art
| # | Decision | Why |
|---|---|---|
| D30 | Themes and standoffs share 100 BPM, 4/4, D minor and one set of chords | Any three must fit. [audio](research/audio.md) |
| D31 | A human composer writes the motifs. Start with a paid pilot of six and one standoff piece | |
| D32 | Every sound and art file has a rights record, and the build fails without one | |
| D33 | Art is made as kits by scripts, with vertex colours and a small palette | [ops](research/ops.md) |

### Story in a shared world
| # | Decision | Why |
|---|---|---|
| D37 | The Territory's player fighting pauses for a story step: a player carrying the white token can't attack or be attacked, by players or by computer gangs, and can pick up only story items. It doesn't cover anybody who carries a named gun. It covers the shared world: the player's own story fights go ahead in a private copy | Act 1 must be playable alone. [STORY](world/STORY.md) |

### The project
| # | Decision | Why |
|---|---|---|
| D34 | Cheat-detection limits, filter lists and keys never go in this repository. A private one holds them | This repository is public |
| D35 | No open-source licence for now | |
| D36 | The desert region is called **the Bonelight**, not the Dollars Desert | "Dollars" is tied to a film series |

### Defaults chosen while planning
Issues are written against these. Say so if you want one changed, and the issues change with it.

| # | Decision |
|---|---|
| D39 | One character per account. Guests get a generated name and type their own once they add an email or passkey. A free rename every 30 days |
| D40 | A game day lasts 2 real hours: 80 minutes light, 40 dark |
| D41 | A town takes about 12 weeks without visits to reach its lowest stage. Keepers always stay, and any town can be rebuilt. Mudwater never falls below Quiet |
| D42 | Rebuilt towns keep their names. Players choose the building and its colours on empty lots, and are named on a board |
| D43 | Enemies and animals die, for everyone, and the next one is somebody else. Each named outlaw is killed, spared or left to their fate once, in each player's own story. Story characters who die do so there too. Keepers can't be attacked, and the game says why. A player killed outside the Territory loses only time |
| D44 | In the Territory the winner takes up to half the carried goods and half the carried money at once. The rest lies in the grave for its owner for 15 minutes, not counting time offline (#660). After 5 a stranger may open it, and the winner's side never may. A hold-up costs 25% of carried goods and money, newcomers are protected for 30 minutes or until they carry more than $10 of goods, and jail is 10 minutes at most |
| D45 | *(Owner.)* The fine for an outlaw brought in, dead or alive, comes from carried money, then banked money: at most $20 or 10%, whichever is less. The fine never takes goods. Goods marked stolen are seized separately |
| D46 | About 100 hours to master a skill, with no limit on how many. No Gambling skill for under-18s |
| D47 | Agents may change an economy number by 10% a week and a source of money by 25% a month, never the market fee. More needs the owner |
| D48 | Quests: at most 8 cards before the player acts. One agent drafts, another edits, and the owner reads what they like |
| D49 | Wordless voices are allowed, recorded by real people with signed rights. No words, no AI voices |
| D50 | Sound effects come from licensed free libraries, made up by agents. A designer is asked for only if testers find them weak |
| D51 | Ledger files are kept 13 months, character snapshots 35 days |
| D52 | Progress is wiped after the private test and the closed test, never from open beta on. 14 days' notice. Names and a keepsake stay |
| D53 | Abuse: a warning, then 1, 7 and 30 days, then closing. Appeals are answered in 7 days, reports in 24 hours. Free text between strangers closes when nobody is on duty; friends and posses keep theirs |
| D54 | The newspaper prints automatic articles only until someone is named to read what players write |
| D55 | Servers in eastern North America. Confirmed once before production, because it can't be changed later |
| D56 | A ceiling of $200 a month, with a waiting line when it is reached, until the owner sets the figure |
| D57 | Published story stays public. New unreleased story goes in the private repository |
| D58 | The credits say plainly what AI did and what people did. No paid age rating for the web version. A plain content note comes before play |
| D59 | No community place of our own at first, only a contact address and a news page |
| D60 | The outlaw camp No Name is not in version 1. The one moving camp is Second Finger Camp |
| D66 | *(Owner.)* Money is dollars and cents. A player's bounty on somebody is $1 to $50 |
| D67 | *(Owner.)* The lost war is our own: the Counties War, with the Lower Counties in butternut brown. No real flag or name appears, because this world has no real nations |
| D68 | *(Owner.)* Wanted posters and the newspaper show the character's name. There are no aliases, because that name is made up already |
| D69 | *(Owner.)* After putting a player down in the Territory, the winner has 8 seconds (20 with the more-time setting) to kill, spare, or leave them to their fate. The goods lost are the same for all three, none pays extra, and the loser can let go at any moment. All three are in version 1. The rope is on for everybody. Whoever doesn't want it turns it off in the settings, and gets a wagon wheel instead. In an agreed fight elsewhere there is only kill or spare, and no goods are lost. [death](research/death.md) |
| D70 | A fight is grit, wounds, cover and counted bullets. Once grit is gone, the next hit kills or wounds, and a second always kills. A shot that can kill is announced 3 ticks ahead, and one that was not announced doesn't kill |
| D71 | Finishing scenes last 2 to 5 seconds, only for standoffs, named outlaws, story deaths and player kills. Only the people in the fight see them, the world doesn't wait, and one tap skips them |
| D72 | Bodies stay 5 minutes in the wild and 2 in town, or 5 where the town is Dilapidated or worse. A player's body stays 90 seconds, then a mound with the goods. Less blood is a setting, off to begin with |

## What only the owner can do
31 issues labelled [`needs-owner`](https://github.com/chz160/the-far-line/issues?q=is%3Aissue+is%3Aopen+label%3Aneeds-owner): money, accounts, papers to sign, public steps and taste. Each issue says how long it takes, what the options are, what is recommended, and what happens without an answer. The first ones are the accounts and test phones, because the standoff can't be tested without them.
