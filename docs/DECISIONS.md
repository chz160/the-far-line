# Decisions

**Working defaults** let work go on. They hold until the owner changes them. Reasons, sources and numbers are in [research](research/). **Owner questions** have a `needs-owner` issue each.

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
| D25 | Opens in the United States first, then country by country | |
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

## Owner questions
1. Monthly cost ceiling, and what happens when it is reached
2. Is this repository to stay public, given the story spoilers in it?
3. Money and choice of composer
4. Company, public street address, lawyer, trademark search and insurance
5. Minimum age of 16 and US first
6. Which region the servers are in
7. The final name and web address
8. Test phones: an iPhone 12 or 13 and a three-year-old mid-range Android
9. Who reviews newspapers and urgent reports, and when
10. (Settled: we write everything ourselves, D38)
11. How fast an unvisited town fades
12. Standoffs without stakes, and what may be lost in the Territory
13. Saying publicly that AI helped make the game
14. Whether progress is wiped between tests
15. How long a day in the game lasts, and the white token (D37)
16. Whether to rename Mudwater. It is close to other western towns in name
17. A second Cloudflare account for staging and load tests
