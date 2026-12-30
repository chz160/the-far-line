# Decisions

**Working defaults** let work go on. They hold until the owner changes them. Reasons, sources and numbers are in [research](research/). What only the owner can do has a `needs-owner` issue.

## Working defaults

### Running the game
| # | Decision | Why |
|---|---|---|
| D1 | Browser game on Cloudflare: one Worker for files and API, one Durable Object per zone copy, one **Bank** object for all money and items, one object per character, D1 for accounts | One vendor, empty zones cost nothing, and one owner for items makes duplication far harder. [server](research/server.md), [data](research/data.md) |
| D2 | Rules are plain TypeScript with a thin Cloudflare layer, and run headless | A rented server stays possible, and tests and simulated players need it |
| D3 | 600 ms world tick; 100 ms beat for standoffs only; every tap gets a visible answer within 100 ms | [design](research/design.md) |
| D4 | The Bank writes a double-entry ledger in the same transaction, copied outside every minute. Every item move has an ID and is safe to repeat | [data](research/data.md) |
| D5 | Emergency switches inside the Bank: trade, market, shops, new money, all writes | |
| D6 | Any disconnection is normal: back within 60 seconds, with nothing lost or copied. Deploys count as a disconnection | |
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
| D16 | Shots go one at a time in a hidden random order. Equal 70% hit chance. A reward for dropping whoever aimed at you. At most two draws, about 45 seconds | Without the reward, choosing a target doesn't matter. [design](research/design.md) |
| D17 | Ranked standoffs are free to enter and pay only fame. No stakes in v1. Friends can share only unranked ones | Staking may count as gambling, and friends could collude |
| D18 | Emptying a gun beforehand happens only in story and unranked play | Ranked must be fair |
| D19 | Only goods carried in the Territory can be lost. Worn gear, named guns and banked goods are safe. The first trip uses a lent kit. No permanent death | |
| D20 | Bounties come only from posted money, pay at most 20% of value destroyed, priced from a fixed table | Never by market price: that has been farmed before |
| D21 | 2% market fee, destroyed | |
| D22 | Computer drifters are clearly labelled, fill empty seats and never enter rankings | |
| D23 | Epitaphs come from templates. Newspaper pieces are held for review before they appear | |

### People and law
| # | Decision | Why |
|---|---|---|
| D24 | 16 and over. Under 18: stranger chat, private messages and card tables off, profile private | [legal](research/legal.md). Needs a lawyer |
| D25 | Opens in the United States first, then country by country. New York stays closed, tests included, until a lawyer says what its Safe by Design Act needs | That law doesn't accept a typed birthday, even for adults. [legal](research/legal.md) |
| D26 | Text only: no player images, links, uploads or voice | |
| D27 | Card games use game money that can't be bought, sold or cashed out, and are for 18+ | |
| D28 | Guests play at once. They need an email or passkey before trade, market or free chat | |
| D29 | Report, block, remove, appeal and a chat off-switch exist before free chat does | |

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
| D37 | The Territory's player fighting pauses for a story step: a player carrying the white token can't attack or be attacked | Act 1 must be playable alone. [STORY](world/STORY.md) |
| D38 | We write everything ourselves, including the Native nations, La Frontera and San Perdido. No content waits for anybody | The owner's decision. We research well and do our best. What to do and avoid is in [SPINE](world/SPINE.md) |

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
| D41 | A town takes about 12 weeks without visits to reach its lowest stage. Keepers always stay, and any town can be rebuilt |
| D42 | Rebuilt towns keep their names. Players choose the building and its colours on empty lots, and are named on a board |
| D43 | Beaten enemies give up or run. No animal is killed. A beaten player outside the Territory loses only time |
| D44 | In the Territory a robber takes half a grave, a hold-up costs 25% of carried goods, graves last 15 minutes, newcomers are protected for 30 minutes, and jail is 10 minutes at most |
| D45 | A captured outlaw's fine comes from carried money, then banked money: at most 200 coins or 10%, never goods |
| D46 | About 100 hours to master a skill, with no limit on how many. No Gambling skill for under-18s |
| D47 | Agents may change an economy number by 10% a week and a source of money by 25% a month, never the market fee. More needs the owner |
| D48 | Quests: at most 8 cards before the player acts. One agent drafts, another edits, and the owner reads what they like |
| D49 | Wordless voices are allowed, recorded by real people with signed rights. No words, no AI voices |
| D50 | Sound effects come from licensed free libraries, made up by agents. A designer is asked for only if testers find them weak |
| D51 | Ledger files are kept 13 months, character snapshots 35 days |
| D52 | Progress is wiped after the private test and the closed test, never from open beta on. 14 days' notice. Names and a keepsake stay |
| D53 | Abuse: a warning, then 1, 7 and 30 days, then closing. Appeals are answered in 7 days, reports in 24 hours. Free chat closes when nobody is on duty |
| D54 | The newspaper prints automatic articles only until someone is named to read what players write |
| D55 | Servers in eastern North America. Confirmed once before production, because it can't be changed later |
| D56 | A ceiling of $200 a month, with a waiting line when it is reached, until the owner sets the figure |
| D57 | Published story stays public. New unreleased story goes in the private repository |
| D58 | The credits say plainly what AI did and what people did. No paid age rating for the web version |
| D59 | No community place of our own at first, only a contact address and a news page |
| D60 | The outlaw camp No Name is not in version 1 |

## What only the owner can do
32 issues labelled [`needs-owner`](https://github.com/chz160/the-far-line/issues?q=is%3Aissue+is%3Aopen+label%3Aneeds-owner): money, accounts, legal papers, public steps and taste. Each says how long it takes, what the options are, what is recommended, and what happens without an answer. The first ones are the accounts and test phones, because the standoff can't be tested without them.
