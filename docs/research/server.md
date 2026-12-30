# Servers and networking

Researched 30 December 2026. Cloudflare facts come from its documentation search, read that day. Prices are US dollars on the paid plan, for 30 days. "Object" means a Durable Object: one small single-threaded server with its own database.

**Short answer.** Sixty players in a zone and 300 to 1,000 online look workable on Cloudflare. If that many people were online all month, zones and connections would cost about **$30 at 10, $86 at 300 and $163 at 1,000**. Recording every item and money change costs more than the zones do: with it, the estimate is **$30, $125 to $306, and $402 to $1,007**, depending on how many rows each change writes. A load test on Cloudflare must still prove it.

## Decisions

1. **Use one Durable Object per zone copy.** It fits the design, needs no machine care, and *empty* zones cost nothing. A zone with one person in it costs the same as a full one. *Confidence: high on fit, medium on 60 players until tested.*
2. **Run the 600 ms tick from an in-memory timer, not alarms.** Alarms can be up to a minute late and cost slightly more at this speed. Re-arm a short `setTimeout` each tick, and stop when the zone is empty. *High.*
3. **Keep standoffs inside the zone's object.** A second timer, in steps of 100 ms, runs for the duelists and watchers only. *Medium-high.*
4. **Let the zone hold the live character under a lease, and the Bank hold all money and items.** The zone owns position, health and combat. A per-player object holds the permanent character. The [Bank](data.md) is one object, so every trade is one transaction, in any zone. *High.*
5. **Write packed rows, never one row per player per tick, and keep the Bank to few rows per change.** Row writes are the easiest way to get a huge bill. *High.*
6. **Send binary changes for nearby things only, with a full snapshot on joining.** *High.*
7. **Predict only the player's own walking.** Combat, loot, trades and standoff results wait for the server. *High.*
8. **Treat disconnection as normal.** Deploys, Cloudflare restarts and phones all cause it. Use our own timeouts on every browser. *High.*
9. **Put every v1 zone in one region of the world**, chosen by the owner. *Medium.*
10. **Keep rules in plain TypeScript with a thin Cloudflare layer.** This keeps a Node server possible. *High.*
11. **Check every connection in our own code.** Use a signed-in, single-use ticket, an Origin check, one live session per character, and a message limit. *High.*

## Findings

### Limits that matter

| Item | Current fact |
|---|---|
| Requests | [Soft limit of 1,000 a second per object](https://developers.cloudflare.com/durable-objects/best-practices/architecture-guidance/); not a promise |
| Connections | [32,768 per object](https://developers.cloudflare.com/durable-objects/api/state/) with the hibernation API; CPU and memory bite first |
| Incoming message | [32 MiB](https://developers.cloudflare.com/durable-objects/platform/limits/), raised from 1 MiB in [October 2025](https://developers.cloudflare.com/changelog/post/2025-10-31-increased-websocket-message-size-limit/). Reject anything over 1 KB ourselves |
| CPU | [30 seconds per message or request](https://developers.cloudflare.com/durable-objects/platform/limits/), refilled by each incoming one; can be set to 5 minutes |
| Memory | [128 MB per isolate](https://developers.cloudflare.com/workers/platform/limits/). [Several objects of one class can share it](https://developers.cloudflare.com/durable-objects/observability/metrics-and-analytics/) |
| Object storage | [10 GB each, no account cap](https://developers.cloudflare.com/durable-objects/reference/faq/); [restorable to any point in 30 days](https://developers.cloudflare.com/durable-objects/api/sqlite-storage-api/) |
| D1 (shared database) | [10 GB each, cannot be raised; one query at a time](https://developers.cloudflare.com/d1/platform/limits/). At 1 ms a query, at most 1,000 a second |
| Queues | [128 KB a message, 5,000 messages a second per queue](https://developers.cloudflare.com/queues/platform/limits/) |

### Prices

| Item | Included | Then |
|---|---|---|
| Plan | | [$5 a month](https://developers.cloudflare.com/workers/platform/pricing/) |
| Object requests | 1 million | [$0.15 a million](https://developers.cloudflare.com/durable-objects/platform/pricing/) |
| Object running time | 400,000 GB-s | [$12.50 a million GB-s](https://developers.cloudflare.com/durable-objects/platform/pricing/), always charged as 128 MB |
| Rows written, objects | 50 million | [$1.00 a million](https://developers.cloudflare.com/durable-objects/platform/pricing/) |
| Rows read, objects | 25 billion | [$0.001 a million](https://developers.cloudflare.com/durable-objects/platform/pricing/) |
| Object storage | 5 GB | [$0.20 per GB-month](https://developers.cloudflare.com/durable-objects/platform/pricing/) |
| D1 | Same row allowances and rates | [Storage $0.75 per GB-month after 5 GB](https://developers.cloudflare.com/d1/platform/pricing/) |
| Queues | 1 million operations | [$0.40 a million; about 3 per message](https://developers.cloudflare.com/queues/platform/pricing/) |
| R2 (files) | 10 GB, 1 million writes | [$0.0185 per GB-month from 1 January 2027 for new subscriptions; $4.50 a million writes](https://developers.cloudflare.com/r2/pricing/). Pay-as-you-go accounts opened before then keep $0.015 until 15 March 2027 |

- Twenty incoming WebSocket messages [bill as one request. Outgoing messages and protocol pings are free](https://developers.cloudflare.com/durable-objects/platform/pricing/).
- There is [no charge for data transfer](https://developers.cloudflare.com/workers/platform/pricing/).
- The front Worker includes [10 million requests and 30 million CPU ms](https://developers.cloudflare.com/workers/platform/pricing/), then $0.30 and $0.02 a million. Opening a socket is one request; its messages are not Worker requests.
- Logs, since 1 December 2026: [50 GB in and 10 GB-month kept are included, then $0.25 and $0.10 a GB](https://developers.cloudflare.com/observability/pricing/). [A log per invocation is on by default](https://developers.cloudflare.com/workers/observability/logs/workers-logs/). Turn it off for zones (`observability.logs.invocation_logs: false`). Also set `traces.enabled: false`, since Cloudflare [plans to turn tracing on by itself](https://developers.cloudflare.com/workers/observability/traces/). At 300 online, 300 players make 778 million messages a month.
- Each metered item is [rounded up to the next million](https://developers.cloudflare.com/durable-objects/platform/pricing/).

### Hibernation, timers and alarms

An object can sleep while its sockets stay open, but [a pending `setTimeout` or `setInterval` prevents that](https://developers.cloudflare.com/durable-objects/concepts/durable-object-lifecycle/). A ticking zone therefore pays for every second:

`2,592,000 s × 0.128 GB = 331,776 GB-s = $4.15 per zone copy per month`

Alarms look like a way round this, since [idle objects eligible for hibernation are not billed](https://developers.cloudflare.com/durable-objects/platform/pricing/). At our speed they do not help. There are 4.32 million ticks a month, and each needs a request ($0.65) and [a written row](https://developers.cloudflare.com/durable-objects/platform/pricing/) ($4.32): $4.97 once allowances are used. They can also be [delayed by up to a minute](https://developers.cloudflare.com/durable-objects/api/sqlite-storage-api/) during failover. Use them for slow jobs.

**Do not rely on one long-running timer.** With a compatibility date of 1 October 2026 or later, a pending timer [keeps an object in memory for at most 15 minutes](https://developers.cloudflare.com/durable-objects/concepts/durable-object-lifecycle/). An object with no incoming events can be removed after 70 to 140 seconds. Re-arm the timer each tick, and have clients send a small heartbeat every 20 seconds. After an unplanned restart nothing runs until an event arrives, so the first heartbeat or reconnect must restart the tick. **That heartbeat must be an ordinary message.** Cloudflare can answer pings by itself, but such a ping never reaches our code, so it could not restart anything. Test a zone of silent players.

### Are 60 players per zone workable?

- **Input:** at 1 to 3 messages a second each, 60 players make 60 to 180 a second, under a fifth of the soft limit.
- **Output:** 60 players at 1.67 ticks a second is 100 messages a second.
- **CPU:** we ran a small test for this note, on Node 22 in our own container. It used 60 players and 40 other characters, with nearby checks and binary changes. Each tick took 0.14 to 0.30 ms typically and 0.71 ms at the 99th percentile. It had no pathfinding, combat, real sockets or storage. Even 50 times slower, it would use about 6% of a tick.
- **Outside evidence:** a browser stealth game [reports running several rooms of up to 16 players in one object at 10 ticks a second](https://dev.to/nightnabbers/how-a-3d-multiplayer-stealth-game-runs-in-a-browser-tab-shared-sim-durable-objects-a-5-byte-1ogh). That is near our numbers in total, not in one crowd.

Cloudflare says to [test broadcast speed separately](https://developers.cloudflare.com/durable-objects/best-practices/architecture-guidance/), so v1 must.

| Test scene | Bytes per tick | Per player per hour | Full JSON per tick |
|---|---|---|---|
| Spread out, 22 things in view | 83 | 0.5 MB | 990 |
| Crowded, 100 in view, half moving | 305 | 1.8 MB | 4,556 |
| Crowded, all moving | 527 | 3.2 MB | 4,566 |

These exclude frame headers, chat and appearance data. The largest join message was 3.1 KB.

### Monthly cost

Assumptions, all adjustable:

- People are online all month. Real daily peaks will cost less.
- Live zone copies: 4, 16 and 30. Three more always-on objects cover chat, the directory and the Bank (which includes the market).
- Each player sends one message a second, and saves to their player object every 5 minutes.
- Each player makes one money or item change every 30 seconds. Each is one Bank request. We show 10 rows a change, the figure in [data.md](data.md), and then 3.
- Each zone writes one packed checkpoint row every 10 seconds.

| | 10 online | 300 online | 1,000 online |
|---|---|---|---|
| Always-on objects | 7 | 19 | 33 |
| GB-s used (objects × 331,776) | 2.32M | 6.30M | 10.95M |
| Billed after 0.4M, rounded up | 2M = **$25.00** | 6M = **$75.00** | 11M = **$137.50** |
| Messages ÷ 20 | 1.30M | 38.88M | 129.60M |
| Player saves | 0.09M | 2.59M | 8.64M |
| Bank requests | 0.86M | 25.92M | 86.40M |
| Requests billed after 1M | 2M = **$0.30** | 67M = **$10.05** | 224M = **$33.60** |
| Zone and player rows | 1.1M | 6.7M | 16.4M |
| Bank rows, at 10 a change | 8.6M | 259.2M | 864.0M |
| Rows billed after 50M | **$0** | 216M = **$216.00** | 831M = **$831.00** |
| Plan | $5 | $5 | $5 |
| **Total, 10 rows a change** | **$30.30** | **$306.05** | **$1,007.10** |
| Total, 3 rows a change | $30.30 | $125.05 | $402.10 |

- **This corrects the first version,** which gave $30, $86 and $193. It assumed zones held items and one row covered every change in a tick. That does not fit one Bank with a full ledger.
- **The Bank is the bill.** Combine small gains, such as ore from one rock, into one change, and use few indexes. At one change every 10 seconds the row cost [triples or worse](data.md). Trimming old ledger rows also counts as writes and is not in the table. At 300 online the ledger grows about 16 GB a month (at 600 bytes a change), past the 10 GB limit, so trimming is required.
- **Empty zones save money.** One extra zone copy is $4.15; one extra player's messages are $0.02. If the 10 players sat in 10 different zones, running time would be $50, not $25. Someone idle for 15 minutes should be sent to the title screen so that the zone can stop.
- **The trap:** one row per player every 10 seconds at 1,000 online is 259 million rows, or $210 after the allowance. One row per player per tick is 4.32 billion, or $4,270. An index adds a written row on inserts, on replaces and when the indexed column changes, [but not otherwise](data.md#cost-shapes-the-ledger).
- Logs, email, file storage, D1, chat history, zone changes and tax are not included. These should be small if zone logs are off.

### Spending controls

Since [13 November 2026](https://developers.cloudflare.com/changelog/post/2026-11-13-spend-management/) an account can set a spending limit on objects, or an email alert only. The limit is blunt: it [rejects new connections and all SQL, but lets open sockets continue](https://developers.cloudflare.com/durable-objects/platform/spend-management/). Play could continue while nothing saves. Joins, zone changes and player saves also fail, because each is a new request to an object. Workers has its own limit, which would block the front door. The limit covers the whole account, is not exact, and leaves out stored data. Run load tests in a separate account. Use alerts and our own player cap first, with the hard limit well above them.

### Saving, and the output gate

After a storage write, [outgoing messages wait until the write is confirmed](https://developers.cloudflare.com/durable-objects/best-practices/rules-of-durable-objects/), including [WebSocket messages](https://developers.cloudflare.com/workers/platform/changelog/historical-changelog/). This suits us: nobody sees an item that is not saved. It also means a write in a tick delays that tick for everyone. Make one zone write per tick at most. The [`allowUnconfirmed`](https://developers.cloudflare.com/durable-objects/api/sqlite-storage-api/) option skips the wait, but only for asynchronous key-value writes and alarms, never SQL. One SQL write in the same batch cancels the benefit. Position checkpoints may use it. Messages sent before the write are not held, so send the tick first and save after. Input gates stop other events cutting in during storage calls, but [awaiting an outside call lets them in](https://developers.cloudflare.com/durable-objects/best-practices/rules-of-durable-objects/). Never await inside a tick: send the Bank a request with an operation ID, and apply the answer on a later tick. Loot and rewards wait in a saved outbox until the Bank confirms. Cloudflare has [retried some failed object calls by itself since 5 November 2026](https://developers.cloudflare.com/changelog/post/2026-11-05-durable-objects-automatic-retries/), so repeats must be harmless.

Use D1 for accounts, moderation and search, not live inventory. The Bank copies its ledger to R2 in batches; Queues are not needed for v1.

### Location

An object is [created near its first request and does not currently move](https://developers.cloudflare.com/durable-objects/reference/data-location/). Only the first call's location hint counts, and it is best effort. A slow tick hides distance well: Ookla data shows [quiet US mobile connections within about 20 to 80 ms, but busy 5G downloads adding over 600 ms](https://datacenterdynamics.com/en/opinions/network-responsiveness-in-ai-a-look-at-north-american-mobile-networks) (via a trade site). So do not download art during a fight.

### Deploys and restarts

Since [30 October 2026](https://developers.cloudflare.com/changelog/post/2026-10-30-durable-objects-deferred-code-updates/), running objects wait for a chance to sleep before taking new code. The wait is 300 seconds by default and [can be set from 0 to 24 hours, or to immediate](https://developers.cloudflare.com/durable-objects/deployments/durable-objects-code-updates/). It is best effort and may end sooner. A ticking zone never sleeps, so it is reset at the end of the wait, [losing memory and dropping sockets](https://developers.cloudflare.com/durable-objects/best-practices/architecture-guidance/). If a zone stops its timer, saves and falls silent for about 10 seconds, it can sleep and take the new code with its sockets still open. Try this first when draining, but keep reconnecting as the fallback. Cloudflare's own updates also reset objects. One guide says to expect restarts, our own deploys included, [once or twice a day](https://developers.cloudflare.com/agents/agent-class/durable-execution/). There is [no shutdown hook](https://developers.cloudflare.com/durable-objects/concepts/durable-object-lifecycle/) to save in. Old and new code [can run side by side](https://developers.cloudflare.com/durable-objects/platform/known-issues/), so messages must work across versions.

### Moving between zones

Each zone has its own socket. The old zone:

1. Freezes the player and saves the character and a transfer number in one transaction. Items stay in the Bank and do not move.
2. Asks the player object to move the lease. The lease number goes up by one, so the old zone can no longer write.
3. Gives the client a single-use ticket lasting 30 seconds.

The client opens the new socket behind a short travel scene, then closes the old one. Every step can be repeated safely. If the new zone is full or silent, the player returns to the old one. Copies fill to 45 before another opens, leaving room for friends; 60 is the hard cap.

### Phones and dropped connections

- On iPhones, a new socket [can hang while connecting after returning from the background](https://bugs.webkit.org/show_bug.cgi?id=308073) (iOS 26.3, filed February 2026, reported still open). Losing Wi-Fi [may not fire a close event](https://bugs.webkit.org/show_bug.cgi?id=247943); that 2022 report is closed as "configuration changed", but Chrome has similar reports. These are bug reports, not documented behaviour. Never trust the socket's own state on any browser.
- Ticks arrive every 600 ms, so 3 seconds of silence means trouble. Reconnect then, on returning to the page, and on a network change.
- Allow 4 seconds per attempt, as in [client.md](client.md). Wait 0.5, 1, 2, 4, then 8 seconds, with randomness so a restarted zone is not swamped.
- Hold the character for 60 seconds. In the Territory it stays in the world and can be hurt or killed, or pulling the plug becomes an escape. In a standoff the last chosen target stands.

### Snapshots, changes and prediction

WebSockets deliver in order, so each change can build on the last message sent. The [acknowledged-baseline scheme](https://www.gafferongames.com/post/snapshot_compression/) used over lossy connections is unnecessary until reconnect, which sends a full snapshot. If a client falls behind, drop it to a fresh snapshot; do not queue old ticks.

Split each zone into 16 × 16 tile squares and send what is within about 24 tiles. Hidden information, such as standoff targets or an emptied gun, must never reach the wrong client.

For walking, [number each input, have the server return the last one handled, and replay the rest](https://gabrielgambetta.com/client-side-prediction-server-reconciliation.html). Client and server share one pathfinder. Others are drawn one tick behind, sliding between tiles. Show a tap marker at once, but hits only when confirmed.

In a standoff, the server sends the draw time and an estimated clock offset. Target changes count by arrival time. The result is decided at the draw, never by who tapped fastest.

### Compared with a rented Node server

| | Durable Objects | One Node machine | Colyseus on that machine |
|---|---|---|---|
| Cost | $30 / $306 / $1,007 with the ledger; $30 / $125 / $402 if lean | About [$42 for 2 dedicated CPUs, 4 GB](https://www.digitalocean.com/pricing/droplets) (seen 30 December 2026), plus backups and a spare. Its own database has no charge per row | Same machine. Hosted: [from $15 a month per location](https://colyseus.io/pricing/). Its [price feed](https://cloud-prod.colyseus.io/api/prices) lists 2 dedicated CPUs with 4 GB at $120 |
| Failure | One zone at a time | Everyone at once | Everyone on that process |
| Upkeep | Little | Updates, security, database, monitoring | Same |
| Networking | We build it | We build it | Rooms, [change syncing](https://docs.colyseus.io/faq) and [reconnects](https://docs.colyseus.io/room/reconnection) included |

One machine would probably be cheaper at 300 and above, mainly because a database there has no charge per row. Rented prices move too: [Hetzner raised new orders sharply from 15 June 2026](https://wz-it.com/en/blog/hetzner-price-increase-june-2026-cpx-ccx-alternatives/), with some plans reported at more than double, after [an earlier rise in April](https://www.hetzner.com/pressroom/statement-price-adjustment/) that also hit existing servers. Its [US plan with 2 dedicated CPUs and 8 GB](https://www.hetzner.com/cloud/general-purpose/) is €43.99 before tax. For one owner, $100 to $150 a month is less than the time spent running machines. The working ceiling is $200 a month ([D56](../DECISIONS.md)). At 10 rows a change, 300 people online all month would pass it. So first cut rows per change. Next, consider moving only the Bank to a rented database. Reconsider everything if the load test fails.

There may be a later way out: on 3 December 2026 Cloudflare announced experimental support for self-hosting objects across several machines with its open-source runtime, `workerd`. Do not plan v1 on it.

## What v1 needs built

- **Rules package** with no Cloudflare imports. *Test: the same seed and inputs give the same state in Node and in a zone object.*
- **Zone object** with timer, join, leave and stop-when-empty. *Test: the timer stops within 30 seconds of the last player leaving, and running-time billing stops.*
- **Tick guard.** At most one catch-up tick, then skip. *Test: a forced 3-second stall does not cause a burst.*
- **Binary message format** with a version number. *Test: random and oversized input never crashes a zone; the previous client version still connects.*
- **Nearby filter and change encoder.** *Test: average crowded tick under 700 bytes; no hidden standoff data in other clients' messages.*
- **Checkpoints and outbox.** One checkpoint per 10 seconds in a reused ring of slots; loot and rewards in an outbox until the Bank confirms. *Test: kill the zone at 1,000 random moments; no item is lost or doubled.*
- **Player object with numbered lease.** *Test: a zone holding an old lease has every write refused.*
- **Zone handoff.** *Test: 10,000 bot transfers with random failures at every step; each player ends in exactly one zone with exact items.*
- **Directory** that chooses copies and keeps friends together. *Test: 200 simultaneous joins never exceed 60 per copy.*
- **Front door.** Sign-in check, Origin check, single-use ticket, and one session per character. Cloudflare's firewall sees only the first request of a socket (see [ops.md](ops.md)), so later messages are ours to police. *Test: a reused or stolen ticket, another site's page and a second tab are all refused or replace the old session cleanly.*
- **Waiting line** when the game reaches the owner's player cap. *Test: with a cap of 300, player 301 sees a place in line and gets in when someone leaves.*
- **Restart recovery.** *Test: kill a zone with 60 players; the tick is running again within 5 seconds of the first reconnect. 60 silent players stay connected for 30 minutes.*
- **Client connection manager.** *Test: on a real iPhone and Android phone, play resumes within 5 seconds of unlocking or switching from Wi-Fi to mobile data.*
- **Walking prediction.** *Test: at 300 ms round trip, a tap shows a response within 100 ms, and correct walking never snaps back.*
- **Standoff steps and clock.** *Test: with 50, 300 and 800 ms delays and one dropped player, everyone sees the same result.*
- **Drain before deploy.** Announce, block new standoffs, wait up to 60 seconds for the running ones, save, sleep, then update. From the pause until a player is back, or 60 seconds have passed, nobody can hurt or kill their character. From the pause until a player is back, or 60 seconds have passed, nobody can hurt or kill their character. *Test: 300 bots return within 60 seconds with no lost items.*
- **Load test on Cloudflare.** *Test: 60 players in one zone for 2 hours, then 1,000 across zones; 99% of ticks within 50 ms of schedule, and under 60 MB of memory per isolate.*
- **Limits on input.** *Test: a client sending more than 10 messages a second is slowed, then dropped.*
- **Cost panel** showing live zones, messages and rows per player-hour. *Test: forecast within 15% of Cloudflare's usage page; alerts at 50%, 80% and 100% of the owner's figure.*

## Risks and traps

- **Timing code misleads.** On Cloudflare, [clocks stand still while code runs](https://developers.cloudflare.com/workers/runtime-apis/performance/). Use its production profiler to measure ticks.
- **Shared memory.** Cloudflare gives no limit on how many zones share 128 MB. Seven zones of 20 MB would break it. Aim for 3 MB a zone, which lets all 30 fit with room to spare, and watch the memory chart.
- **Wrong birthplace.** A setup script can create every zone near itself. Always pass the location hint.
- **The Bank is a single point of failure.** If it stops, play can go on but nobody gains or trades. Show this plainly, and keep loot in the outbox.
- **Restoring one zone** or character to yesterday can repeat rewards. The Bank's permanent operation IDs must refuse them. Rehearse recovery.
- **Quiet but occupied zones** cost full price. With 10 people online, guide them together.

## Not confirmed

- Real tick time, broadcast delay and storage-confirmation delay on Cloudflare.
- Our own Node timing and byte figures were not run again in the second check.
- How often a busy zone restarts. "Once or twice a day" comes from a guide about agents. In an [open bug report](https://github.com/cloudflare/workerd/issues/8244), users describe every socket on an object dropping at once, one of them 21 to 24 times a day per device. Run a zone for a week without deploys and count.
- Whether auto-reply heartbeats count as billed requests. The [pricing page](https://developers.cloudflare.com/durable-objects/platform/pricing/) exempts them only from running time. We use ordinary messages, so it no longer matters much: about $1 a month for 1,000 players online all month.
- That overwriting a ring slot bills as one row. Cloudflare's own runtime counts one with an integer key or a `WITHOUT ROWID` table and an upsert; check it once on a real bill.
- The rows per Bank change (3 or 10) and how often players make one. Both are our guesses, and they decide the bill.
- Whether a zone with sockets really sleeps during a drain.
- Whether each socket message makes its own log entry, and how large it is.
- The "about 28 ms" idle delay in the first version, and that the stealth game was not limited by CPU. Neither was found.
- An official Colyseus players-per-process figure. It says to load-test.
- Non-Cloudflare pages other than the price pages were seen only as search extracts.

Checked: 2026-12-30, 62 claims checked, 16 corrected. Questions left open were then researched again from opened pages the same day.
