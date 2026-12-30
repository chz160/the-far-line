# Building and running the game

Researched 30 December 2026. Pages could not be opened, so facts come from search extracts, including Cloudflare's documentation search. "Judgement" marks my own view. Legal points are our own reading, not advice.

## Decisions

| # | Decision | Why | How sure |
|---|---|---|---|
| 1 | Split the project in two now: a public code repository, and a private one for unreleased story, secrets, filter lists and cheat-detection limits | A public push cannot be reliably taken back | High |
| 2 | Treat every deploy, and any unplanned drop, as a short reconnect: save, warn, close, rejoin in the same place | A zone with a constant tick never sleeps, so Cloudflare will reset it, sometimes without warning | High |
| 3 | Three environments: a preview per pull request, one lasting staging copy, and production. Put staging and load tests in a separate Cloudflare account | A Workers spending limit reached by a test stops every Worker in the same account. Give each preview its own databases and buckets too | High |
| 4 | Build art as kits: Blender run by script for shared parts, code for simple props, a small fixed palette | Easy for agents to repeat and check | Medium |
| 5 | Ship glTF with Meshopt. Use vertex colours or one palette texture. Use KTX2 only for larger textures | Quick to unpack, covers animation, and three.js supports it; flat colour needs few textures | Medium-high |
| 6 | Keep zones in our own small, versioned JSON format, with a validator and an in-browser editor | Buildings, spawns and secrets need game rules that general map tools do not know | Medium |
| 7 | Write simulated players in TypeScript, using the real network code | They must trade, fight and travel, not just open connections | High |
| 8 | Moderate in layers: word list and rate limits, then a classifier, then a person. No automatic bans. Chat must have a safe fallback when the classifier is busy or down | Classifiers will misread western talk, and Cloudflare caps their calls per minute | High |
| 9 | Use Cloudflare's own logs, error grouping and alerts. Keep the item and moderation record in our own storage | Built in and cheap, but logs last only 7 days | High |
| 10 | Start with no code licence (all rights reserved). If open source is wanted, use AGPL-3.0 for code only | Rights can be given later but not taken back | Medium |
| 11 | Open in four steps, each with a pass or fail gate | One owner cannot support a sudden crowd | Medium |

## Findings

### Art

- **Tool version.** Blender 5.2 LTS came out on 14 July 2026 and is [supported until July 2028](https://www.blender.org/releases/5-2/). Pin it. Run it by script (`blender -b --python script.py`); live agent links reportedly [time out on glTF exports](https://skills.sh/vladmdgolam/agent-skills/blender-mcp).
- **Modular people.** One skeleton, with separate parts such as head, hair, hat, torso, legs, boots and holster. Four options in only five of those slots already gives 1,024 combinations (4 to the power of 5), above the target of 500. One free pack makes [12 outfits from 62 parts](https://quaternius.com/packs/modularcharacteroutfitsfantasy.html).
- **Free packs.** [Kenney](https://kenney.nl/support), Quaternius and [KayKit](https://kaylousberg.itch.io/kaykit-adventurers) release CC0 work, usable without credit. I found no CC0 western character set from them. Reuse skeletons and animations; make our own clothes.
- **Paid packs.** Synty's one-time licence (version of 9 July 2026) says source files [must not be shared outside your team](https://syntystore.com/pages/one-time-purchase-licence), covers five seats, and forbids uploading files to outside services to generate 3D models. Earlier versions also barred using assets as input to generative AI. Keep them out of a public repository, and ask Synty before any agent works on them.
- **Meshopt or Draco.** Meshopt's author reports unpacking at [1 to 3 GB a second in a desktop browser](https://github.com/zeux/meshoptimizer/tree/master/js). Draco is often smaller but slower to unpack, and does not cover animation; Meshopt [covers shapes, morphs and animation](https://gltf-transform.dev/modules/extensions/classes/EXTMeshoptCompression). three.js [loads it](https://threejs.org/docs/pages/GLTFLoader.html) once its decoder is set. Measure on a real phone.
- **KTX2.** It saves graphics memory: one Khronos example falls [to 21 MB, 22% of its former size](https://github.com/KhronosGroup/3D-Formats-Guidelines/blob/main/KTXArtistGuide.md) (so about 95 MB before). Its better-quality mode can [download larger than JPEG](https://www.donmccurdy.com/2024/02/11/web-texture-formats/).

### AI-made art

- **Ownership.** The US Copyright Office says [prompts alone do not give enough human control](https://ipwatchdog.com/2025/01/29/part-two-copyright-office-ai-report-says-creative-prompting-doesnt-constitute-authorship/) for authorship. On 2 March 2026 the Supreme Court [declined to hear](https://www.mayerbrown.com/en/insights/publications/2026/03/supreme-court-denies-review-in-ai-authorship-case) a challenge to a ruling that a work needs a human author. That is not a ruling of its own, and how much human input is enough stays open. Work made purely by agents may have weak protection. Record human choices and edits.
- **Disclosure.** Steam asks about [AI content that players see](https://www.pcgamer.com/software/ai/steam-updates-ai-disclosure-form-to-specify-that-its-focused-on-ai-generated-content-that-is-consumed-by-players-not-efficiency-tools-used-behind-the-scenes/), not behind-the-scenes tools. EU labelling duties [began on 2 August 2026](https://www.cookiebot.com/en/eu-ai-act-article-50-transparency-compliance/), with lighter terms for clearly artistic work. Machine-readable marking is a duty on makers of AI systems, and the extra time for older tools ended on 2 December 2026. The lighter terms still ask for disclosure. See [legal.md](legal.md#eu-ai-act). In a December 2025 survey [85% of players were negative, 63% as negative as the form allowed](https://quanticfoundry.com/2025/12/18/gen-ai/); the people chose to take part. Say plainly in the credits how the game is made.

### Maps

- [Tiled](https://doc.mapeditor.org/en/stable/reference/json-map-format/) has a documented JSON format. [LDtk](https://ldtk.io/json) has an official schema, but its format changes with updates. Both are 2D tools. Neither knows our game rules.
- One source file per zone should build into two outputs: a client file, and a server file with collision, spawns and secrets. The client file must never hold a secret (judgement).

### Simulated players

- General tools cost memory. k6 plans for [1 to 5 MB per simple user](https://grafana.com/docs/k6/latest/testing-guides/running-large-tests/), so 1,000 users need 1 to 5 GB before any game logic. That figure is not specific to WebSockets.
- Run bots in two ways: against the rules alone at high speed, for the economy; and over real connections, for load.

### GitHub Actions

- **Cost.** Standard runners are free for public repositories, with [4 processors, 16 GB of memory and 14 GB of disk](https://docs.github.com/en/actions/reference/runners/github-hosted-runners). The free plan allows [20 jobs at once, 6 hours a job and 10 GB of cache](https://docs.github.com/en/actions/reference/limits). Private repositories get smaller machines (2 processors, 8 GB) and draw on [$12 a month of included compute](https://docs.github.com/en/billing/reference/product-usage-included), about 2,000 Linux minutes at $0.006 each. Without a payment method, jobs then stop. Run heavy tests from the public repository.
- **Forks.** Secrets are [not passed to workflows from forks](https://docs.github.com/actions/using-workflows/events-that-trigger-workflows), and the token is read-only. `pull_request_target`, a common way secrets leak, is [blocked by default from 2 December 2026](https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/), in public repositories only. Never add a policy that allows it. Comment-started jobs [remain risky](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning).
- **Production approval.** Environments with a required reviewer are [free on public repositories only](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments); on Free, Pro and Team plans a private repository cannot require a reviewer. So the approved deploy must run from the public repository and fetch the private content with a read-only key held in that environment. Keep the production token there too. Leave "prevent self-review" off, or a lone owner cannot approve. Never print private content in that job or save it as a build artifact. Cloudflare still [documents an API token](https://developers.cloudflare.com/workers/ci-cd/external-cicd/github-actions/) for this, and tokens can be [limited to one Worker](https://developers.cloudflare.com/workers/authorization/). Changing web addresses needs a further permission; leave it out of the deploy token.

### Previews and deploys

- **Previews.** Since 22 September 2026, Worker Previews give each branch [its own address and its own Durable Object storage](https://developers.cloudflare.com/changelog/post/2026-09-22-worker-previews/). They are [public unless protected](https://developers.cloudflare.com/workers/previews/). Their calls to other Workers [reach the deployed copy](https://developers.cloudflare.com/workers/previews/resources/), which can touch live data. KV, D1 and R2 are shared as well unless each preview is given separate ones.
- **Resets.** Since 30 October 2026, an active object normally keeps old code for [up to 300 seconds by default](https://developers.cloudflare.com/changelog/post/2026-10-30-durable-objects-deferred-code-updates/), and the wait can be set as high as [24 hours](https://developers.cloudflare.com/durable-objects/deployments/durable-objects-code-updates/). This is best effort: an object can be reset sooner. If it sleeps first, sockets survive; if not, they drop. Timers [prevent sleep](https://developers.cloudflare.com/durable-objects/best-practices/websockets/), so busy zones will drop. There is [no shutdown signal](https://developers.cloudflare.com/durable-objects/concepts/durable-object-lifecycle/), so save as you go.
- **Mixed versions.** The front Worker and a zone [can briefly run different versions](https://developers.cloudflare.com/durable-objects/platform/known-issues/). Each message format must work with the version before it.
- **Rollback.** You can return to any of the last 100 versions, but [not past a change that adds, renames, moves or deletes an object class](https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/). Stored data does not roll back. Ship such changes alone.
- **Restore.** Each SQLite object can return to [any point in the past 30 days](https://developers.cloudflare.com/durable-objects/api/sqlite-storage-api/). Restoring one player but not the person they traded with can copy or lose items, so repair from the item record instead.

### Feature flags

- Cloudflare's Flagship entered [public beta on 26 May 2026](https://developers.cloudflare.com/changelog/post/2026-05-26-public-beta/). Changes spread within seconds, with [percentage rollouts](https://developers.cloudflare.com/flagship/concepts/). I found no price or final release.
- For version 1, a small settings object of our own is enough (judgement).

### Watching the game

- **Logs.** Since 1 December 2026 the paid plan includes [50 GB of intake a month, then $0.25 per GB](https://developers.cloudflare.com/observability/pricing/). Storage is charged as well: 10 GB-months included, then $0.10 each. A full 50 GB kept for 7 days is about 11.7 GB-months, or roughly $0.17 extra. Logs are kept for [7 days at most](https://developers.cloudflare.com/workers/observability/logs/workers-logs/).
- **Errors.** [Workers Issues](https://developers.cloudflare.com/workers/observability/issues/) groups server errors and can call webhooks or coding agents, once switched on. It does not appear to cover browsers, so clients must send errors to our own endpoint.
- **Measures.** Analytics Engine keeps [3 months](https://developers.cloudflare.com/analytics/analytics-engine/limits/) and [samples its data](https://developers.cloudflare.com/analytics/analytics-engine/sampling/) when busy. Never count items with it.
- **Private analytics.** Cloudflare Web Analytics is free and uses [no cookies, local storage or fingerprinting](https://developers.cloudflare.com/web-analytics/about/). Inside the game, count events such as "finished the tutorial" by day, without chat, names or full addresses.
- **Zone cost.** Cloudflare's example of [100 always-running objects costs $412.50 a month in running time](https://developers.cloudflare.com/durable-objects/platform/pricing/), about $4.15 each before rounding. Requests and the $5 plan bring that example to $419.30. Stop the tick in empty zones. That is Cloudflare's example, not our bill: ours is estimated in [server.md](server.md), at about $30 a month for 10 online, $125 to $306 for 300 and $402 to $1,007 for 1,000. Logs, email and tax are not in those figures.
- **Spending.** Since 13 November 2026 there are alerts and hard limits, [set separately for Workers and Durable Objects](https://developers.cloudflare.com/workers/platform/spend-management/). Neither is exact, and neither covers stored data. The Workers limit blocks every Worker in the account. The Durable Objects limit refuses new connections and all reads and writes to storage, but open connections keep running and keep costing. **So players could play on with nothing being saved.** Use alerts and our own player cap on production. A zone that cannot save must stop trades and close.
- **Reaching the owner.** Cloudflare can send alerts by [webhook on every plan](https://developers.cloudflare.com/notifications/get-started/configure-webhooks/); PagerDuty needs a Business plan. Webhook to a phone app. Also use a checker outside Cloudflare, because Cloudflare's own alerts may fail with it.

### Cheating, bots and attacks

- With the server deciding everything, what remains is automation, several accounts per person, and seeing hidden data. Do not send what a player cannot see.
- Expect a long fight. One news site says Old School RuneScape [banned over 6.2 million bot accounts in 2026](https://www.notebookcheck.net/Old-School-RuneScape-finally-feels-fair-again-as-Jagex-bans-6-2-Million-bots.1313053.0.html). It also says the game is now winning, so steady work pays. Some players claimed bots used [mass false reports](https://www.gamesradar.com/games/mmo/mmo-community-fears-pvp-bots-have-formed-a-cartel-using-false-reports-to-get-you-banned-if-you-kill-them-for-their-illegal-loot-bringing-old-school-runescapes-bot-problem-to-a-boil), which is unproven, but report counts must still never punish by themselves. Lower the reward: trade limits for new accounts and falling returns from repeated farming.
- Cloudflare's attack protection is [unmetered on every plan](https://developers.cloudflare.com/ddos-protection/about/). But firewall and rate rules see [only the first WebSocket request](https://developers.cloudflare.com/network/websockets/). Limits on moves, chat and trades must live in our own code. Cloudflare's rate-limit binding is [approximate and per location](https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/).
- Turnstile is free. Tokens last [300 seconds and must be checked on the server](https://developers.cloudflare.com/turnstile/get-started/server-side-validation/). They are meant to work once, but reuse is not always caught at once, so record used tokens ourselves. Use it at sign-up, not during play.

### Moderation

- **Do not use Google's Perspective.** It [closes on 31 December 2026](https://perspectiveapi.com/), tomorrow.
- **Llama Guard 3** runs on Cloudflare at [$0.484 per million input tokens](https://developers.cloudflare.com/workers-ai/models/llama-guard-3-8b/), plus $0.030 per million out, with no data kept. Meta's own test shows a [4% false positive rate](https://huggingface.co/mav23/Llama-Guard-3-8B-GGUF). At that rate it would wrongly flag 400 of 10,000 harmless lines, before anyone says "I'll shoot that outlaw". The test used AI conversations, not game chat. People here talk about killing all day, because that is the game. Only a threat to a real person is an offence, so test for that difference.
- **Clef-flash**, from October 2026, costs [$0.038 per million input tokens](https://developers.cloudflare.com/changelog/post/2026-10-09-clef-omni-workers-ai/) and returns a [probability per answer](https://developers.cloudflare.com/workers-ai/concepts/decision-models/), so we choose the cut-off. 100,000 checks a day at 200 tokens is about $0.76 a day, against $9.68 for Llama Guard. I found no accuracy figures for chat.
- **Clef 2**, released 11 December 2026, is described as the most accurate of that family. It costs [$0.24 per million input tokens](https://developers.cloudflare.com/workers-ai/platform/pricing/), so $4.80 a day for the same load. Test both on our own lines.
- **Call limits.** Cloudflare allows [500 calls a minute for Clef and 300 for Llama Guard](https://developers.cloudflare.com/workers-ai/platform/limits/). 100,000 a day averages only 69 a minute, but 1,000 players each sending one line every two minutes is already 500. Queue, skip repeated lines, and ask for a higher limit before launch. If the classifier fails, keep the word list and allow set phrases only.
- **Models get withdrawn.** Cloudflare [retired 24 models on 20 November 2026](https://developers.cloudflare.com/changelog/post/2026-11-05-planned-model-deprecations/) with about two weeks' notice. Keep the classifier replaceable.
- **OpenAI's** [model](https://developers.openai.com/api/docs/models/omni-moderation-latest) is free, but another company sees player text, and its lowest tier allows only 250 calls a minute and 5,000 a day.
- **UK.** The Online Safety Act [covers small services](https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/helping-small-services-navigate-the-online-safety-act) where users meet, and needs a written risk assessment. Ofcom [fined a suicide forum £950,000](https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/ofcom-fines-online-suicide-forum-950000) on 13 May 2026. That was an extreme case, not a guide to our risk. `legal.md` has a small-service example.
- **EU.** Very small firms are excused from [the platform section](https://www.springlex.eu/en/packages/dsa/dsa-regulation/article-19/) of the Digital Services Act. The basic hosting duties, to take notices and explain removals, sit in another section and so still appear to apply. A firm outside the EU also needs a legal representative there; I found no small-firm exemption. See `legal.md`.
- **US.** Updated children's privacy rules have applied in full [since 22 April 2026](https://www.finnegan.com/en/insights/articles/coppas-amended-rule-is-now-in-full-effect-what-operators-need-to-know.html). `legal.md` sets out the minimum age, the duty to report child sexual abuse material, and the 48-hour removal rule for intimate images. The moderation tools must support all three.

### Public repository and licence

- After a push is erased, commits can [still be reached through forks, cached pages and pull requests](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), and GitHub Support does not remove non-sensitive data. It cannot clean other people's forks. Spoilers are unlikely to count as sensitive.
- `docs/world/SPINE.md` and `docs/WORLD_BIBLE.md` already hold late-story facts. This repository is public (D34), so treat them as seen. Published story stays public, and new unreleased story goes in the private one (D57).
- With no licence, others may [view and fork on GitHub but not reuse](https://choosealicense.com/no-permission/). AGPL makes people who run a [changed copy as a service](https://choosealicense.com/licenses/agpl-3.0/) offer its users the code; an unchanged copy brings no such duty. State clearly which files the licence covers, and give art and story their own notice. PlaneShift, an older online game, has [open code and closed art](https://planeshift.it/License).

## What v1 needs built

**Art and maps**
- An asset build command. *Test: two runs give identical files; it fails on an off-palette colour, a triangle count over budget, or a missing credit.*
- A credits file listing source, licence and AI use for each asset. *Test: an unlisted asset fails CI.*
- A modular character kit. *Test: a script renders at least 500 combinations; 30 random ones pass review for holes and clipping.*
- A death kit: fallen poses for every person and animal, wound marks, blood stains, a burial mound and buzzards. *Test: "less blood" removes spray, pools and open wounds, and never hides a body.* See [death.md](death.md).
- Zone schema, validator and two-output build. *Test: it rejects unreachable stops, dangling ids and blocked spawns; a planted secret never appears in the client file.*
- An in-browser zone editor. *Test: moving one building changes only that building in the file.*

**Testing and release**
- Headless players that travel, fight, trade, chat and reconnect. *Test: 1,000 for 60 minutes on staging; the 600 ms tick holds, and item totals equal items made minus items destroyed.*
- An economy run. *Test: 30 simulated days finish overnight and report money made, money removed and the best farming route.*
- CI on every pull request, with actions pinned by commit. *Test: a fork's pull request passes with no secrets present.*
- Dependency control: a locked package list, install scripts off by default, and a wait before taking new releases, because agents add packages readily. *Test: CI fails on an unlocked package or one newer than the waiting time.*
- Deploy with approval, warning, save, and reconnect after growing random delays. *Test: deploy with 300 bots online; all are back within 60 seconds, as in `server.md`, and 99% within 30, with nothing lost or copied.*
- Servers accept the current and previous client versions, and tell older ones to reload. Keep the last release's files online for open tabs. *Test: last release's client plays on the new server; an older one gets a clear reload prompt.*
- Switches for trading, sign-ups, chat, each event and read-only mode. *Test: each works within 60 seconds without a deploy.*

**Running it**
- An append-only item and trade record outside the logs. *Test: any item can be traced from creation to now.*
- A zone that cannot save must stop itself. *Test: with storage refused, trades stop at once and players are disconnected with a clear message, not left playing unsaved.*
- Account safety: hardware keys on Cloudflare, GitHub and the domain registrar, and a weekly encrypted copy outside Cloudflare (see `data.md`). *Test: the game is rebuilt in an empty account from that copy.*
- A restore drill. *Test: one damaged player is repaired within 60 minutes; nobody else changes.*
- Alerts for spending, error rate, slow ticks, failed saves and login failures. Include a check from outside Cloudflare. *Test: a forced fault, and a full stop of the game, each reach the owner's phone within 5 minutes.*
- A browser error endpoint with a size limit and rate limit. *Test: an error shows build and zone, with no chat text or token.*
- A status page hosted outside the game's Cloudflare account. *Test: it loads while the game is stopped.*

**Safety and support**
- A report button on all player text, saving nearby messages as evidence. Threats, child safety and intimate images go to the top and alert the owner. *Test: a report reaches the queue in 10 seconds, an urgent one reaches the owner's phone within one minute, and the reporter can block at once.*
- A moderator page: mute, remove text, rename, suspend, undo and a permanent record. *Test: every action has a name, reason and end date, can be reversed, and can be appealed while suspended.*
- A chat fallback. *Test: with the classifier switched off or over its limit, unchecked free text is not shown and set phrases still work.*
- A filter test set of at least 1,000 lines written for the game, including harmless western talk. *Test: false positive and miss rates are shown on every filter change.*
- Bot scoring that only raises a review flag. *Test: a high score alone cannot suspend anyone.*
- A bug button that attaches build, zone and recent event numbers. *Test: an agent can find the matching logs.*
- A written plan for four cases: outage, copied items, account theft, threat to a person. *Test: each is rehearsed once.*

**Keeping secrets**
- A private content repository joined at deploy, and marker strings in it. *Test: CI fails if a marker appears in public code, the client, source maps, logs or a preview.*

**Opening in steps** (all numbers here are suggestions)
1. *Private standoff test, 10 to 30 adults the owner invites.* Pass: duels finish on real phones, and people ask to play again.
2. *Invited closed test, 50 to 100.* Pass: 14 days with no lost or copied items, and reports answered within 24 hours.
3. *Open beta, with a waiting line.* It opens at 50 online, then 150, then 300 at most. Pass: the 1,000-bot test, a restore drill and two deploys during play.
4. *Launch.* Pass: 30 days inside the cost ceiling ($200 a month until the owner sets it, D56), with no open safety bug, and the legal documents in `legal.md` in place for each country opened. Any step that lets in the public, including step 3, needs those documents first.

Progress is wiped after steps 1 and 2, with 14 days' notice, and never from the open beta on (D52). Say so before each step.

## Risks and traps

- **Agents reading player text.** Error reports, names and chat can contain instructions aimed at a coding agent. Pass them as marked data, and give that agent no production access.
- **Secrets in the client.** Players read every file. Send story text only when reached.
- **Tests blocked by our own defences.** Free Bot Fight Mode [cannot be skipped](https://developers.cloudflare.com/waf/feature-interoperability/). A signed pass of our own does not get past it, because it acts first. Turn it off on staging or allow the test machines' addresses, then use the signed pass for our own checks.
- **One owner, all hours.** Safe switches must work while the owner sleeps. Consider set phrases only when nobody can answer reports.
- **Public build output.** The deploy job runs in a public repository. Treat its logs and artifacts as public.
- **Outside pull requests.** Agree contribution terms before accepting one, or changing the licence later becomes hard.

## Not confirmed

- GitHub's own statement that the December block is fully in force. The changelog says it starts on 2 December and maintainers report blocked jobs.
- Any way for GitHub to sign in to Cloudflare without a stored token. Cloudflare's [own guide](https://developers.cloudflare.com/workers/ci-cd/external-cicd/github-actions/) asks for one, and a [request to change that](https://github.com/cloudflare/wrangler-action/discussions/435) has no answer. Limit the token to our own Workers and give it an end date. Cloudflare's December 2026 sign-in feature works the other way round, from a Worker to other services.
- Meshopt against Draco at 3.7 ms and 169 ms for a million triangles. The cited page could not be checked, so the figures were removed.
- The 6.2 million bot bans (one news site, no publisher statement).
- That the AGPL never covers art. The only source was a comment in another project, so it was removed.
- Flagship's price and final release date. Cloudflare says [prices come later](https://blog.cloudflare.com/flagship/).
- Any classifier's error rate on game chat, and whether Cloudflare would raise its call limits for us. We must measure it.
- How many simulated players fit on one free runner.
- Four minor points were not rechecked: Tiled's format page, KTX2 against JPEG download size, the comment-started job warning, and the Blender link reports.
- How UK, EU and US rules apply to this game. We read them country by country before opening there (D74).
- The full text of Synty's and other paid licences. I saw extracts only.

Checked: 2026-12-30, 72 claims checked, 24 corrected. Questions left open were then researched again from opened pages the same day.
