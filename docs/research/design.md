# Design evidence for the riskiest systems

Researched and independently rechecked 30 December 2026. Most sites blocked page fetches. **[read]** means the paper was opened; **[calc]** means our own calculation. Everything else rests on search summaries of the linked page: check before quoting. Numbers under "Decisions" and "What v1 needs built" without a source are proposed starting values, to be tuned in play. What happens when a player or anyone else dies is in [death.md](death.md).

## Decisions

1. **Resolve standoff shots one after another in a hidden random order. The fallen do not fire.** If all shots land together, sensible play often leaves nobody standing. In an order, somebody always survives. *Very sure of the maths; fairly sure it feels better.*
2. **In the ranked standoff, every gun has the same hit chance (start at 70%).** Even a one-point gap makes "both shoot the best shot" the only stable answer. *Very sure of the maths.* **But equal guns alone make the choice of target pointless** (see Findings). Add a reward for dropping the player who was aiming at you, so that reading hints matters. The working default is 25% less for a survivor who did not (D16). *Sure a reward is needed; its size needs playtests.*
3. **Two draws at most, about 45 seconds in all, and no prize if all three are still standing after the second.** If two or three are still standing after the first draw, draw again. This ends stalemates and removes the reward for passing. *Fairly sure; length needs playtests.*
4. **Friends may share a standoff, but never a ranked one.** Nothing is staked in version 1. Two colluders beat the third about nine times in ten. *Very sure.* With ten people online, three willing strangers will be rare, so open ranked play at announced hours, not all day. *Fairly sure.*
5. **Label computer drifters clearly, and use them everywhere.** They fill seats, never pose as people. *Sure on honesty; moderately sure on the effect.*
6. **Combat runs on a 0.6-second tick, but the client answers every tap at once.** A tick is 600 ms, everywhere. A step is 100 ms, in standoffs only. A beat is a beat of the music, also 600 ms at 100 BPM. *Fairly sure.*
7. **Death is common and shown. What it costs a player is small: time, and goods carried in the Territory.** Skills, story, worn gear, story guns and banked goods are safe. The six named guns are lost (D73). A horse ridden into the Territory can be killed. The first trip uses a lent kit. *Decided (D19).*
8. **A bounty posted by a player pays at most 20% of the value destroyed, from money already posted.** Never new money. Looted goods do not count as destroyed. Computer bounties pay a fixed wage from a listed source (D20). A player may post $1 to $50 on one target. Value losses by a fixed cost table, never by market price, which players can fake. *Very sure on both principles; 20% is borrowed from EVE.*
9. **A 2% market fee, destroyed on sale, and a weekly health sheet for the economy.** *Fairly sure.*
10. **Epitaphs are built from templates. Newspapers are free text, held for review before publishing.** *Fairly sure.*
11. **Dialogue: at most 140 characters a card, two to four replies, always skippable.** *Moderately sure.*
12. **No separate tutorial. Walk within seconds, and a standoff against drifters inside five minutes.** *Fairly sure.*

## Findings

### Three-way duels

- With everyone firing at once, there is often one stable outcome in which [the worst shot has the best chance of survival](https://link.springer.com/article/10.1007/BF01753447) (Kilgour, 1971). This holds in many cases, not all.
- When a random survivor shoots each turn, with accuracies of 100%, 80% and 50%, the stable plan is for both weaker players to aim at the strongest. Survival is then [29.0%, 34.8% and 36.2%](https://arxiv.org/pdf/math/0606181), so the weakest does best **[read]**.
- In fixed turn order, the weakest may do best by [shooting into the air](https://arxiv.org/pdf/math/0606181) and letting the others settle it **[read]**.

**Our proposed rules, calculated [calc].** Three players pick targets secretly. A hit removes a player. Up to two draws are made. A sole survivor takes everything, two split it, three get nothing. A shot at someone already down is wasted. In the table, an all-miss first draw ends the game. Playing on instead cuts "three left" from 3% to 0.1% and moves the other figures by about two points at most.

| Case | A wins | B wins | C wins | Two left | Three left | Nobody left |
|---|---|---|---|---|---|---|
| All 70%, shots land together, aiming in a ring (stable) | 17% | 17% | 17% | 2% | 3% | **44%** |
| All 70%, shots in random order, same ring (stable) | 31% | 31% | 31% | 4% | 3% | **0%** |
| 90/70/50%, random order, all aim at the strongest they can (stable) | 20% | 27% | **42%** | 9% | 1% | 0% |
| 90/70/50%, random order, random aim | **43%** | 30% | 21% | 5% | 1% | 0% |
| All 70%, random order, A and B team up on C | 30% | 55% | **6%** | 7% | 3% | 0% |

Rows may not add to 100% because of rounding. What this shows:

- An order always leaves someone standing, because the last person to fire is alive.
- With unequal guns there was only one stable set of fixed choices: gang up on the best shot. That punishes skill.
- The same happens with guns as close as 71/70/69%, though the pull weakens as the gap shrinks.
- **With equal guns, whom you aim at makes no difference to your own expected prize.** If each rival aims at a different person, you expect 32.4% of the pot whichever you shoot. If both aim at you, 6.8% either way. If neither does, 58.0% either way. All eight ways of not passing are "stable" only because nobody can gain by changing. An earlier draft read this as "the game becomes reading people". It does not: perfect hints would be worth nothing.
- Hitting before the other player still matters, but that is luck. Letting a player who scored a hit shoot first in the second draw does not fix it.
- **One fix that works on paper:** a survivor who did not drop their own attacker gets 25% less. Correctly guessing which of two rivals is aiming at you is then worth 4.7 points (32.8% against 28.1% of the pot). That counts the second draw between two survivors, and attackers from either draw. With one draw only it would be 28.4% against 24.3%. The scripts are on the `handoff-scripts` branch. A larger reward makes reading matter more. It also makes two players aiming at each other the stable pattern, which suits a western.
- Passing always lowered your own expected prize in the equal-gun game, by 7 to 13 points.
- Collusion cuts the stranger's chance of winning outright from about 31% to 6%.

### Hidden choices that stay fun

- People are readable. In a study of 360 students playing [300 rounds of rock-paper-scissors](https://arxiv.org/pdf/1404.5199), winners tended to repeat their choice. In the authors' model, not in the experiment, some patterned strategies earn [about 10%](https://arxiv.org/pdf/1404.5199) more than perfect randomness when prizes are large **[read]**. Showing a rival's recent habits may therefore give an edge, but only once the target choice affects the prize.
- Designer David Sirlin argues such games need [unequal and unclear payoffs](https://sirlingames.squarespace.com/articles/rock-paper-scissors-in-strategy-games.html). Ours can come from grudges, prices on heads and suspect guns.
- Marvel Snap has both sides choose at once and stops at six rounds, giving [about three to four minutes a match](https://www.gamedeveloper.com/game-platforms/designers-don-t-sleep-on-marvel-snap-s-simultaneous-turns). Its director says [three on average, five at most](https://gamesbeat.com/ben-brode-bets-super-speed-will-make-marvel-snap-stand-out/). Each player may [double the stake once](https://gamesradar.com/marvel-snap-is-turning-the-entire-multiverse-into-a-chaotic-card-game-where-bluffing-is-half-the-battle). We should test one public "raise".

### Combat on a tick

- Old School RuneScape's server acts every [0.6 seconds](https://oldschool.runescape.wiki/w/Game_tick), so a tap waits anywhere from 0 to 0.6 seconds.
- One study put the limit for the shooter Quake 3 at roughly [150 to 180 ms](https://web.cs.wpi.edu/~claypool/papers/csgo-net-local-21/paper.pdf), while EverQuest 2 players reportedly tolerated hundreds of milliseconds. Our fights must feel like choosing, not aiming.
- In one Counter-Strike study, delay on the player's own device hurt [about twice as much](https://web.cs.wpi.edu/~claypool/papers/csgo-net-local-21/paper.pdf) as network delay.
- A study of action games points to [brief freezes on impact, matching sound and camera control](https://arxiv.org/abs/2208.06155) as the main makers of impact.
- "Grit" has precedent. Staff on Uncharted said its red screen shows [luck running out, not wounds](https://gamespot.com/articles/heres-a-surprising-cool-uncharted-fact-you-probabl/1100-6460243/). Few players knew, so ours must be explained. Grit is one part of a fight, beside wounds, cover and counted bullets (D70). When it is gone, the next hit kills or wounds.

### Loss on death

- Ultima Online lost "an extraordinary number" of players to random killing. Its developers say subscribers [roughly doubled](https://www.raphkoster.com/2018/03/28/uo-postmortem-from-gdc2018/) after a safe world was added; published counts show slower growth, about 1.6 times in a year.
- EVE's boss called the first ship loss the moment when a newcomer [commits or quits](https://pcgamer.com/eve-online-to-implement-grief-counselling-when-new-players-lose-their-first-ship). Claims that early death *causes* people to stay are secondhand.
- Albion Online uses steps: [safe, then knocked down, then full loss](https://guildorder.com/fr/games/albion/guides/open-world-survival-and-flagging).
- Old School RuneScape gives [15 minutes](https://oldschool.runescape.wiki/w/Gravestone) to reach your grave. The clock stops when you log out or idle for more than 10 seconds, which suits phones.
- What version 1 does with all this is in [death.md](death.md): a violent world, with a light penalty.

### Bounties and reputation

- In Ultima Online, killers treated the bounty list [as a leaderboard](https://www.technologyreview.com/2023/02/17/1068027/ultima-online-oldest-metaverse/amp/). Koster says its first reputation score failed because it put [different kinds of behaviour on one scale](https://www.raphkoster.com/?p=16034).
- EVE's 2012 redesign paid [20% of the value destroyed](https://www.eveonline.com/news/view/the-retribution-of-team-super-friends), never more than was left in the pool. A [second post in November](https://www.eveonline.com/article/more-retribution-for-team-super-friends) kept the figure. Cheating with a friend therefore lost money, as long as "value" was honest.
- **"Value" can be faked.** Also in 2012, EVE paid war points by the market value of what was destroyed. Five players [pushed up the price of a cheap item, then blew up loads of it](https://www.eveonline.com/news/view/the-fw-exploit-2012). The press put the gain near five trillion in game money; the developer said it had not verified that, and took the profits back. A 20% rate gives no protection when an item's price is inflated more than fivefold.
- Even so, EVE [switched player bounties off](https://forums.eveonline.com/t/player-bounties-killrights-temporarily-disabled/273017) on 13 October 2020, as part of server performance tests. We found no announcement of their return, but also no official status from 2024 to 2026.
- An Electronic Arts team flagged suspicious pairs by comparing social ties with match behaviour, on data with [over 170,000 players each](https://arxiv.org/pdf/2203.05121) **[read]**. At our size, a list of repeated pairs is enough.

### Market, sinks and inflation

- Old School RuneScape's market tax began at 1% in December 2021 and rose to [2% on 29 May 2025](https://oldschool.runescape.wiki/w/Grand_Exchange), capped at 5 million coins. Some of it buys and deletes items.
- New World shows the opposite danger: [money too scarce](https://kotaku.com/new-worlds-economy-is-so-busted-players-are-bartering-1847904272), and players bartering. Developers said the totals were healthy, so averages can hide poor newcomers.
- EVE tracks prices with [chained price indices](https://www.eveonline.com/news/view/eve-economy-update-eve-vegas-2015-report): a basket that is updated as items change. By 2012 money had grown thirteenfold while consumer prices [fell almost a quarter](https://www.eveonline.com/article/price-indices-february-2012), so counting money alone misleads.

### Alive with ten people

- Early World of Warcraft research found that others mostly serve as [audience, company and spectacle](https://dx.doi.org/10.1145/1124772.1124834).
- A 2026 review pooled nine studies: people enjoyed human opponents more than computer ones, with a [medium-to-large effect (g = 0.63, likely range 0.32 to 0.94)](https://arxiv.org/pdf/2607.24749), though studies varied widely **[read]**.
- Yet after PUBG added bots in 2020, weekly play time rose [about 49%](https://business.gmu.edu/news/2026-04/fake-it-until-they-make-it-fueling-confidence-and-persistence-ai) and time with friends 28%, but games played only 17%, according to a university study of 3,798 players. It covers one shooter during the first lockdowns and did not measure whether people came back. Players knew some opponents were bots but could not tell which. We should not copy that: it would poison a game about reputation.
- Labels also keep us clear of the law. The EU's duty to tell people when they are dealing with an AI system [has applied since 2 August 2026](https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force). Simple scripted drifters are outside it on [our reading of the law](legal.md#eu-ai-act).
- Dark Souls and Death Stranding leave [traces from absent players](https://www.cheatcc.com/articles/how-death-stranding-s-asynchronous-multiplayer-works/), such as warnings and bridges.
- Guild Wars 2 events [give full experience to everyone who takes part](https://wiki.guildwars2.com/wiki/Event), with no group needed.

### Player writing

- Elden Ring messages use [fixed templates and a limited vocabulary](https://arxiv.org/pdf/2204.10949) **[read]**. Expect jokes and innuendo anyway.
- The letter-writing game Kind Words had to act on [just under 3%](https://kotaku.com/kind-words-a-game-about-sending-nice-letters-to-strang-1840537946) of over half a million letters.
- In a Call of Duty study, acting on a player's offensive chat cut later reports about that player by [about 31%, and on offensive names by 46%](https://arxiv.org/pdf/2411.01057). Fast action beat slow action. Harsher chat penalties were not clearly better overall **[read]**.
- Under UK law, services where users meet each other's content must [assess illegal-content risk](https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/quick-guide-to-online-safety-risk-assessments/) and check whether children are likely to use them. The first assessment is due within three months of launch. Ofcom says its guidance covers [services of all sizes](https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/helping-small-services-navigate-the-online-safety-act); we found no exemption for small games. See `legal.md`.

### Quests and dialogue

- World of Warcraft capped quest text at [511 characters](https://www.gamedeveloper.com/game-platforms/gdc-learning-from-i-world-of-warcraft-i-s-quest-design-mistakes). Its designer Jeff Kaplan wanted limits because players click through without reading. The team behind the MMO WildStar later [set 140 characters](https://gdcvault.com/play/1015113/TweetQuest-Telling-Stories-in-140) for quest text. That is a precedent, not proof that it works better.
- Text can still win on phones. Inkle's 80 Days had over half a million words on phones, and its co-founder says small screens and [tapping to continue](https://gamedeveloper.com/business/-i-80-days-i-building-the-perfect-text-adventure-for-mobile) keep readers from feeling overwhelmed.

### First session

- Poki, a large web-game portal, advises [5 MB at first and 8 MB in total](https://developers.poki.com/guide/web-game-engines). A separate [requirements page](https://sdk.poki.com/new-requirements) asks for under 8 MB at first. Its data ties each extra 10 MB to conversion of [about 0.8 in the USA and 0.6 in Brazil](https://www.w3.org/2018/12/games-workshop/slides/12-size-matters.pdf) (2018; apparently a multiplier). We plan 6 MB to walk in the first town, and the build fails at 8 MB.
- One game cut from 40 MB to 6 MB went from [29.5 to 3.7 seconds](https://poki.com/blog/what-makes-high-quality-browser-game) median load, and visitors who started playing rose from 50% to 72%. The game was also rebuilt, so size may not explain all of it.
- Across three games and over 45,000 players, tutorials raised play time by [up to 29% in the most complex game](https://grail.cs.washington.edu/projects/game-abtesting/chi2012/) and made no significant difference in the simpler two. Teach only what cannot be discovered.

## What v1 needs built

- **Standoff rules engine**, separate from graphics. *Test:* 100,000 simulated matches never end with nobody standing; at equal accuracy each seat wins within one percentage point of the others. With perfect hints, the best target earns at least four points more of the pot than the worst when exactly one rival is aiming at you.
- **Sealed choices.** *Test:* a recorded network session shows no player's target or shot order reaching another client before the draw. Hints are sent as their own events.
- **Honest but imperfect hints.** *Test:* hints point to the real target about 65 to 75% of the time, measured from logs; the figure is one setting. With two possible targets a coin toss is right 50% of the time, so the 55% first proposed would be close to noise.
- **Emptied gun.** It must leave a clue and be checkable before the match. *Test:* checking always finds it; ranked play forbids it.
- **Standoff pacing and balance.** *Test:* the median match is under 45 seconds. A weekly report warns if the most famous player, or any one seat, draws over 60% of aim, or if passing exceeds 15%. A missing player's seat is taken by a drifter within 10 seconds. A dropped player keeps their last choice.
- **Ranked entry.** *Test:* friends, posse members and accounts paired more than three times in a day cannot meet in ranked play. A match with a drifter carries no rank. Ranked play opens at announced hours, and the unranked standoff is always available.
- **Combat response.** *Test:* a tap shows a visible and audible reaction within 100 ms with 300 ms of simulated network delay. The result arrives on the next server tick. One queued action can be replaced until that tick.
- **Grit display.** *Test:* four of five new players can explain after one fight that grit is luck, and that the bullet after it is real.
- **Territory gate.** *Test:* entry names exactly what can be lost, needs a deliberate confirmation, and offers a lent kit. No item outside that list ever changes hands on death.
- **Grave recovery.** *Test:* 15 minutes that pause when offline. A robber gets at most half; the rest waits for its owner (D44). The same side taking the same victim again within 24 hours gets nothing, and the goods stay in the grave. A side is everyone who hurt the victim in the last 30 seconds, plus their parties and posses at that moment ([death.md](death.md)). Other robbers are not affected, so a friend cannot kill you first to make you immune to them.
- **Bounty ledger.** *Test:* a simulated pair trading kills for 1,000 rounds always ends poorer. The payout never exceeds either the posted money or 20% of value destroyed. Looted goods do not count as destroyed. Losses are valued by a fixed cost table; a test that inflates a market price a hundredfold leaves the payout unchanged.
- **Separate records** for killing, theft, debt and kindness. *Test:* no single combined score exists. Posters show crimes and a way to settle them, never a ranking by price.
- **Computer lawmen and an off switch.** *Test:* a wanted player is pursued with nobody else online; bounties can be disabled without a deploy, returning posted money.
- **Market fee and health sheet.** *Test:* every cent has a recorded source and exit, and they reconcile daily to zero difference. The sheet shows money per active player, median newcomer balance after five hours, and a price index of 30 common goods.
- **Town buyers with price floors and ceilings.** *Test:* a lone player can sell basic goods and buy bullets, food and repairs at any hour.
- **Drifters.** *Test:* each has a visible mark and an honest profile. They never enter player rankings, and they give up seats to people.
- **Traces.** *Test:* a new player alone in the world meets at least three signs of real players in ten minutes: a grave, a repaired building or a song.
- **Gathering events.** *Test:* an hourly event, announced five minutes ahead, works with 1 to 60 players. Everyone who takes part is rewarded.
- **Epitaph builder and newspaper queue.** *Test:* a report hides text from the reporter at once. Text is removed everywhere, including cached copies, within a minute of a decision. An epitaph for a player's character is shown to nobody until that player says yes.
- **Dialogue system.** *Test:* automated checks reject cards over 140 characters or more than four replies. A log keeps past lines, and the objective can be understood without reading them.
- **First-session measures.** *Test:* record load, first step, first talk, first standoff, first meeting, and return next day. Aim for 70% of visitors starting play, which Poki calls [solid](https://poki.com/blog/how-we-made-cannon-clash-load-fast-and-boosted-conversion); its guide for one engine asks for [65% or more](https://defold.com/extension-poki-sdk/best-practices).
- **Town decay at low population** (missing from the first draft). *Test:* simulate 60 days with ten people online at peak. No town drops below its two or three keepers, at least one town visibly improves each week, and no essential shop or story step sits in a building that can vanish.
- **Fame that friends cannot farm** (missing from the first draft). *Test:* songs, epitaphs and visits from the same small circle quickly stop adding fame; a simulated ring of five accounts gains no more than one honest player.
- **Skill pacing** (missing from the first draft). *Test:* a table in data gives hours to each milestone for all 12 skills, and simulated players of 30 minutes a day see a clear gain every session in the first week.

## Risks and traps

- **Staked standoffs may count as gambling.** Players would put up game money on a result decided partly by chance. `legal.md` closes card tables to 16 and 17-year-olds and notes that Australia rates even minor simulated gambling R 18+, whatever the currency. It does not cover standoffs. So we launch with free entry and a fixed prize of fame, no money stakes and no "raise". A named gun is the one thing that can be lost at the table (D73).
- **The order of fire looks unfair.** "I was shot before I fired" will annoy people. Show the order clearly and playtest it against simultaneous fire.
- **Fame paints a target.** Even with equal guns, players may gang up on the famous. Watch their win rate.
- **Second accounts defeat every pair rule.** Value-destroying payouts are the real defence; detection only helps.
- **Outlaws will carry nothing,** making bounties worthless. So capture or death at a hunter's hands also brings jail and a fine: $20 or 10% of the outlaw's money, whichever is less, and never goods (D45). Destroy the fine, and count it as value destroyed.
- **Thin markets lie.** With ten sellers, one person can set a price. Use seven-day medians.
- **Newspapers can defame real people.** Review before publishing needs a named person and time every week. Otherwise ship templates only.

## Not confirmed

- No good study of people playing three-way duels under rules like ours. One [27-student test](https://www.stat.berkeley.edu/~aldous/Research/Ugrad/MoonSooChoi.poster.pdf) with five players differed from theory. Our calculation ignores hints, grudges and emptied guns. It checks fixed choices, not every random mixture with unequal guns.
- No study directly comparing labelled with unlabelled bots on retention.
- Any next-day return figure for a browser MMO, or any browser figure for 7 or 30 days. CrazyGames gives [6.7% next day on average](https://docs.crazygames.com/resources/monetizing-action/) and calls [10 to 15% strong](https://docs.crazygames.com/resources/basic-launch-metrics/), without sample sizes. Use those as a rough guide and set our baseline from our own first month.
- Whether 0.6 seconds suits gunfights. No source tests it; prototype 0.4 and 0.6.
- How much of a dead player's gear Albion destroys. Shop and fan guides say about 30%, without a source. No decision rests on it.
- That Guild Wars 2 events scale with numbers in exactly the way we want; the search did not return the rules.
- That 80 Days had 600,000 words on phones. Search supports "more than half a million", and about 750,000 for the later PC version.
- Not rechecked: Koster's remark on a single reputation scale, the Death Stranding article, and the 27-student test above.
- Whether staked standoffs are simulated gambling in any country.

Checked: 2026-12-30, 52 claims checked, 9 corrected. Questions left open were then researched again from opened pages the same day.
