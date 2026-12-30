# Durable state, economy integrity and accounts

Researched 30 December 2026. "DO" means Cloudflare Durable Object. Figures marked *design* are our own proposals or sums, not sourced facts. Pages could not be opened: Cloudflare facts come from its documentation search, the rest from search summaries. Checked a second time the same day; see the last line.

## Decisions

1. **Keep all money and items in one Durable Object, the Bank.** A trade is then one local database transaction, so nothing can be lost between two objects. Splitting it early invites the hardest bugs. Create it on purpose, near most players: it cannot move afterwards. *High confidence for 300 to 1,000 players, subject to a load test.*
2. **Cross every remaining boundary with a fixed operation ID, a saved outbox and a safe repeat.** Quest rewards, loot and death still cross from a zone or character to the Bank. *High.*
3. **Write a double-entry ledger in the same transaction as each change, and copy it to locked R2 storage.** Restoring the Bank also rewinds the ledger inside it, so the evidence must live elsewhere. A lock stops mistakes, not a stolen admin login, so also keep a copy with another provider. *High.*
4. **One DO per character** for position, skills, quests and appearance. It holds no money or items. A numbered lease lets only one zone write to it. *High.*
5. **Repair with correcting entries first; rewind the Bank last.** A rewind punishes honest players. *High.*
6. **Put the emergency stop inside the Bank, not in KV.** KV can serve an old value [for 60 seconds or more](https://developers.cloudflare.com/kv/concepts/how-kv-works/). *High.*
7. **Accounts, passkeys, sessions and bans go in D1**, separate from game state. *Medium-high.*
8. **Play as a guest at once. Upgrade with an emailed code or a passkey.** No passwords. Email is the baseline because passkeys often fail in in-app browsers. *High.*
9. **Email a six-digit code, not only a link.** Mail scanners can use up links. *High.*
10. **Use Cloudflare Email Service behind a small adapter.** It is cheap, but still beta with an unpublished starting quota. *Medium.*
11. **Guests cannot trade, use the market or chat freely.** Throwaway accounts become less useful. *Medium; the owner decides.*
12. **Do not offer passkeys to the public until the web address is final.** They are tied to it. *High.*
13. **Use spending alerts first. Set a hard Cloudflare spending limit only as a last resort, well above normal, and run staging in a separate account.** Reaching the limit stops the Bank from saving. *High.*
14. **Give guests a one-time code to move their character** to another browser or the Home Screen app. *High.*

## Findings

### What one object guarantees

- `transactionSync()` commits everything or, if the callback throws, rolls everything back. The callback [cannot be asynchronous](https://developers.cloudflare.com/durable-objects/api/sqlite-storage-api/).
- Replies are [held until pending writes are saved](https://developers.cloudflare.com/durable-objects/best-practices/rules-of-durable-objects/).
- Two objects have [no shared transaction](https://developers.cloudflare.com/durable-objects/best-practices/architecture-guidance/).
- One object has a soft limit of [1,000 requests a second](https://developers.cloudflare.com/durable-objects/platform/limits/), not a promise, and 10 GB of storage on the paid plan. When full, writes fail with `SQLITE_FULL`; reads and deletes still work.
- An object is created near whoever first calls it and [does not move](https://developers.cloudflare.com/durable-objects/reference/data-location/). A location hint counts only on the first call and is best effort. Create the Bank from a deploy script with a hint, never by a test or a first visitor.
- *Design sum:* 1,000 players each making one operation every 10 seconds is 100 a second. The Bank awake all month uses about 332,000 GB-seconds, 83% of the 400,000 included, so zones will mostly be billed at $12.50 per million.

### Retries

- Since 5 November 2026 the platform [retries failed object calls](https://developers.cloudflare.com/changelog/post/2026-11-05-durable-objects-automatic-retries/) up to four times, starting none after 10 seconds. A method does not run twice because of this unless marked `retryable()`. These retries multiply our own: three tries of ours can become 15 calls. Turn platform retries off (`maxRetries: 0`) on the outbox sender.
- That does not remove the need for operation IDs. If a call fails *after* arriving, only the caller can [decide whether to repeat it](https://developers.cloudflare.com/durable-objects/best-practices/error-handling/). Do not retry `.overloaded` errors.
- Alarms run [at least once](https://developers.cloudflare.com/durable-objects/api/alarms/), with up to six retries from a 2-second delay. After that they stop, so catch errors and set the next alarm yourself.
- The [outbox pattern](https://microservices.io/patterns/data/transactional-outbox) saves the message in the same transaction as the change. The receiver must recognise repeats.

### The transfer rules (*design*)

**Inside the Bank.** Every item has one owner: a character, a listing, a trade, a grave, or the world. Each operation carries an ID, a request fingerprint and the expected item versions. In one transaction the Bank:

1. returns the saved result if the ID is known, or refuses if the ID is known with a different fingerprint;
2. checks the stop flag, ownership, versions and balances;
3. moves the items and money;
4. writes ledger lines that sum to zero for each kind of asset;
5. saves the result.

Creating money is a transfer from a named "world source" account; destroying it is a transfer to a "world sink". Money is counted in whole cents, never decimals.

**Across the boundary.** Operation IDs describe the event, not the attempt: `quest:{character}:{quest}`, `death:{id}`, `loot:{spawn}:{character}`. The sender records the event and outbox row together, then sends until the Bank answers. If it does not know what happened, it sends the same ID again. Keep one-time IDs (quests, deaths) for ever and other IDs longer than the 35-day outbox. Count this in the Bank's storage.

**Escrow.** A market listing moves the item to the listing's ownership. Sale, cancellation and expiry compete in one object, so only one wins. A direct trade is a single swap after both players confirm the same offer version; any change clears both confirmations.

**If the Bank must be split later.** Use a saga: reserve at the sender, credit at the receiver, then finalise. After a timeout, ask the receiver before refunding. Refunding on a timer alone duplicates goods.

### Cost shapes the ledger

Paid-plan storage includes [50 million rows written a month, then $1 per million](https://developers.cloudflare.com/durable-objects/platform/pricing/), and 5 GB, then $0.20 per GB-month. Deletes count as writes. [Each index row updated adds one](https://developers.cloudflare.com/durable-objects/api/sqlite-storage-api/), and Cloudflare bills the `rowsWritten` figure.

Counted with Cloudflare's published runtime on a PC, not on a real bill:

| Change to one row | Integer key | Text key | Text key, `WITHOUT ROWID` | Integer key and 2 indexes |
|---|---|---|---|---|
| Insert | 1 | 2 | 1 | 3 |
| Update or upsert, no indexed column | 1 | 1 | 1 | 1 |
| `INSERT OR REPLACE` over a row | 1 | 2 | 1 | 3 |
| Delete | 1 | 1 | 1 | 1 |

So use integer keys or `WITHOUT ROWID`, and an upsert rather than `INSERT OR REPLACE`.

*Design sums, assuming 10 rows and 600 bytes an operation, for the Bank alone:*

| Average online, all month | Operations each | Rows a month | Row cost | Ledger growth |
|---|---|---|---|---|
| 100 | one per 30 s | 86 million | about $36 | 5 GB |
| 300 | one per 10 s | 778 million | about $728 | 47 GB |
| 1,000 | one per 10 s | 2,592 million | about $2,542 | 156 GB |

The table leaves out requests (about $1, $12 and $39) and the cost of trimming. Trimming is charged as writes. In the count above a delete is one row however many indexes there are, so it adds at most one write for each ledger row kept. The second case fills the object in about 6 days, the third in about 2. So batch gathering, book ammunition when loaded rather than per shot, use few indexes, and trim archived ledger rows.

**Spending limits.** Since 13 November 2026 Cloudflare offers [account-wide limits per product](https://developers.cloudflare.com/changelog/post/2026-11-13-spend-management/). At a Durable Objects limit, [new requests, SQL reads and writes and new alarms are refused](https://developers.cloudflare.com/durable-objects/platform/spend-management/). Late alarms are held, and dropped if more than seven days old. Stored data is not counted, the limit is not an exact maximum, and staging in the same account can use it up. Limits made in the dashboard do not email anyone by themselves; add an alert.

### Backups and recovery

- SQLite objects can be [restored to any point in the last 30 days](https://developers.cloudflare.com/durable-objects/api/sqlite-storage-api/). The restore is in place, applies to that whole object and happens on restart. It can be undone. It does not work in local development. The restore is called from inside the object, so [build and deploy the restore command](https://developers.cloudflare.com/durable-objects/api/sqlite-storage-api/) before it is needed.
- Since 22 December 2026 an object can be [exported, including a past state](https://developers.cloudflare.com/changelog/post/2026-12-22-durable-objects-export/), without waking it. There is no import. A past state needs the `cf` tool 1.2.0 or later.
- Exports are limited to [two at once and 10 starts a minute](https://developers.cloudflare.com/durable-objects/observability/export-database/), and may miss recent writes or report `incomplete`. Cloudflare describes them as a debugging tool, not a bulk backup. So each character must send its own snapshot.
- D1 has the same [30-day recovery on paid plans](https://developers.cloudflare.com/d1/platform/limits/), with 10 restores per 10 minutes for each database.
- R2 [bucket locks](https://developers.cloudflare.com/r2/buckets/bucket-locks/) block deletion and overwriting for a set time, but anyone with admin rights on the bucket can remove the rule. Uploading the same name again fails with a 409 error, so the archiver must then compare hashes and carry on. R2 includes 10 GB and 1 million writes a month; storage rises to [$0.0185 per GB-month from 1 January 2027](https://developers.cloudflare.com/r2/pricing/) for new subscriptions. Existing pay-as-you-go accounts keep $0.015 until 15 March 2027. One ledger file a minute is about 43,000 writes.
- K2, Cloudflare's event log, is in [public beta with a 10 GB cap](https://developers.cloudflare.com/k2/). Do not use it for the ledger.

**Rewinding only one side** is the trap. Rewind a character and it may finish a quest again; the permanent quest ID stops a second reward. Rewind the Bank and it forgets rewards the character thinks it received. Keep outbox rows for 35 days, give the Bank a restore number, and resend later operations when that number changes (*design*). A blocklist keeps known-bad operations from returning.

### Live schema changes

- Since 30 October 2026, active objects [keep old code for up to 300 seconds by default](https://developers.cloudflare.com/durable-objects/deployments/durable-objects-code-updates/), then reset. This is best effort: it can happen sooner. Old and new code will talk to each other, and an object may [skip intermediate versions](https://developers.cloudflare.com/durable-objects/platform/known-issues/).
- A sleeping character may wake months later on a very old schema. Keep every migration step in the code.
- Objects in [separate Workers](https://developers.cloudflare.com/durable-objects/best-practices/architecture-guidance/) are not reset by each other's deploys. Put the Bank in its own Worker.

### The precedent for an emergency stop

In November 2021 *New World* [disabled every form of player wealth transfer](https://www.pcgamer.com/amazon-disables-new-world-wealth-transfers-to-fight-gold-dupe-exploit) to contain a gold duplication bug. A [fix reportedly opened another exploit](https://www.nme.com/news/new-world-gold-cheat-fix-causes-another-gold-cheat-3086260), some players [triggered it by accident](https://www.pcgamer.com/players-are-accidentally-triggering-new-worlds-latest-gold-duplication-exploit), and trading was [shut off again](https://ibtimes.com/new-world-trading-disabled-again-due-another-duplication-exploit-3338675) about two weeks later. Build the switch before launch and cover every route.

### Accounts

**Guests and sessions**

- Safari deletes [script-written storage after seven days of browser use](https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/) without interaction on the site. Server-set first-party cookies are [not capped that way](https://bugs.webkit.org/show_bug.cgi?id=237350). The exception is a [server hidden behind another company's address](https://webkit.org/blog/11338/cname-cloaking-and-web-privacy/), which is also capped at seven days. Serve the game and sign-in from the same host. Keep the guest key in a server cookie, never in localStorage.
- A Home Screen app on iPhone has [storage separate from Safari](https://webkit.org/tracking-prevention/). Since Safari 17.2 [cookies are copied when the icon is made](https://developer.apple.com/documentation/safari-release-notes/safari-17_2-release-notes), so a guest may carry over, but this is untested for us and does not cover iOS 16. An in-app browser probably shares nothing. A one-time transfer code covers all of these. Because two places can then hold one cookie, never treat a second holder as theft: sites that did [signed people out of both](https://bugs.webkit.org/show_bug.cgi?id=325412).
- Browsers send cookies when opening a WebSocket from any site. [Check the Origin header](https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet) and set `SameSite`, or another site could play as the visitor.
- `__Host-` cookies must be [Secure, have path `/` and no Domain](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie). Chrome caps cookies at [400 days](https://developer.chrome.com/blog/cookie-max-age-expires); Firefox has done [the same since version 132](https://bugzilla.mozilla.org/show_bug.cgi?id=1913161). Renew them on visits.

**Passkeys**

- A passkey only works with [the site identity it was made for](https://www.w3.org/TR/webauthn-3/), for that passkey's life. [Related origins](https://passkeys.dev/docs/advanced/related-origins/) can help another address use old passkeys, but only while the old domain is kept. Chrome 128, Safari 18 and [Firefox 152 (16 June 2026)](https://www.firefox.com/en-US/firefox/152.0/releasenotes) support them.
- Embedded browsers in social apps are [reported as a known broken case](https://securityboulevard.com/2026/07/known-broken-passkey-combinations-and-workarounds/) (vendor source). On Android, the host app must [enable support](https://developer.android.com/identity/sign-in/credential-manager-webview).
- SimpleWebAuthn's server package [calls Workers a compatible runtime](https://github.com/MasterKale/SimpleWebAuthn/blob/master/README.md), but its changelog says support is unofficial and tested only from time to time. Version 14.2.0 was current in December 2026. Avoid versions before 13.3.2, which fixed a minor security flaw, and test it in Workers ourselves.

**Email**

- Sending has been in [public beta since 16 April 2026](https://developers.cloudflare.com/changelog/post/2026-04-16-email-sending-public-beta/). Sending to players needs the paid plan: [3,000 emails a month included, then $0.35 per 1,000](https://developers.cloudflare.com/email-service/platform/pricing/).
- New accounts begin with a ["conservative" daily limit](https://developers.cloudflare.com/email-service/platform/limits/) whose size is not published. Our own account's limit can be [read through the API](https://developers.cloudflare.com/api/email-sending/limits/methods/get/). Past it, sends fail. Addresses that bounced or complained are [blocked from later sends](https://developers.cloudflare.com/email-service/concepts/suppressions/), so show a clear message and accept recovery codes.
- The domain [must use Cloudflare DNS](https://developers.cloudflare.com/email-service/configuration/domains/). Setup adds a strict anti-forgery rule (DMARC `p=reject`) if none exists. Use a separate subdomain so other mail is not affected.
- The final US standard, NIST 800-63B-4, [no longer accepts email](https://pages.nist.gov/800-63-4/sp800-63/changelog) for this kind of check. That is acceptable for a game, but owner and admin accounts must use passkeys or hardware keys.
- Scanners have [used up one-time links](https://github.com/orgs/supabase/discussions/41618); Supabase calls it [the most common cause](https://supabase.com/docs/guides/troubleshooting/otp-verification-failures-token-has-expired-or-otp_expired-errors) of failed links. Opening a link must do nothing until a button is pressed.
- Codes must be [single-use, stored safely and tied to one person](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html), and replies must not reveal whether an address has an account.

**Bots and limits**

- Turnstile tokens last [300 seconds and are meant for one use](https://developers.cloudflare.com/turnstile/get-started/server-side-validation/), but reuse detection is only eventually consistent. Record used token hashes ourselves. The free plan allows [20 widgets](https://developers.cloudflare.com/turnstile/plans/).
- The Workers rate limiter is [approximate and counts separately in each location](https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/), over 10 or 60 seconds. Exact limits, such as five guesses, need a database counter. The free firewall plan has [one rate rule](https://developers.cloudflare.com/waf/rate-limiting-rules/), by address only, over 10 seconds.

**Data rights and children**

- EU law allows [one month to answer a request](https://eur-lex.europa.eu/eli/reg/2016/679/2016-05-04/eng), extendable by two. Since 5 February 2026 UK law instead sets the time in a [new Article 12A](https://www.legislation.gov.uk/eur/2016/679/article/12A), which can pause the clock while identity or the request is being clarified. The UK regulator accepts deleted data lingering in backups if it is put ["beyond use"](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-erasure/) and people are told so. UK [complaint rules](https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/06/new-data-protection-complaints-law-now-in-force/) apply since 19 June 2026; see `legal.md`.
- The US children's rule covers general-audience services with [actual knowledge](https://ftc.gov/tips-advice/business-center/guidance/complying-coppa-frequently-asked-questions) that a user is under 13. Its amended version has applied since [22 April 2026](https://www.hunton.com/privacy-and-cybersecurity-law-blog/coppa-rule-amendment-compliance-deadline-approaches) and requires a [written retention policy](https://www.fenwick.com/insights/publications/what-the-amended-coppa-rule-means-for-data-retention-practices).

## What v1 needs built

Limits here are *design* starting values.

**Economy**

- **Bank object.** Test: 1 million random operations with injected crashes, repeats and reordering. Every ledger group sums to zero, no balance is negative, and every item has exactly one owner.
- **Operation IDs.** Test: the same request sent 100 times at once changes state once and returns one result. The same ID with different contents is refused.
- **Outbox and sender.** Test: kill the sender or Bank at each step. All rewards arrive exactly once within 60 seconds of recovery.
- **Trade and market escrow.** Test: cancel, buy and expire a listing at the same moment, 10,000 times; exactly one succeeds. Changing an offer clears both confirmations.
- **Load test.** Test: 200 operations a second for one hour, 95% finished within 100 ms at the Bank. If it fails, reduce operations before considering shards.
- **Ledger archive.** Files go to R2 every minute, numbered and hashed. Test: rebuild all balances from a checkpoint plus files. A missing file raises an alarm, and no row is trimmed before its file is verified. Uploading a file twice is harmless.
- **Reconciliation.** Fast checks every five minutes, a full check nightly. Test: a planted extra cent is found, alerted, and pauses transfers automatically.
- **Emergency stop.** Separate switches for trade, market, shops, new money, and all writes. Test: once the switch is confirmed, no later transfer commits; players see a plain notice; walking and talking still work.
- **Repair tool.** Trace an item or operation, preview a correction, then apply it with a reason. Test: a planted duplicate passed through five players is traced and removed by new ledger lines, with no history edited.

**State and recovery**

- **Character object and lease.** Test: after a zone handoff, late writes from the old zone are refused.
- **Snapshots.** Characters save one after a session, at most daily. Test: restore a character from R2 into staging and compare every field.
- **Recovery drill.** Test: before launch and quarterly, rewind a staging Bank by one hour, resend outboxes, reconcile, then undo. Record the time taken. Also test what players see when a spending limit is reached.
- **Migrations.** Numbered and run once on wake-up; add first, remove in a later release. Test: a saved fixture from every past version opens correctly, and old and new code pass each other's call tests.

**Accounts**

- **Guest play.** Test: a new visitor is in the game after the age question, with no other form, and returns after 30 days with the same character, in Safari and Chrome. Guest cookies last up to 400 days, renewed on each visit.
- **Guest transfer.** A short-lived, one-use code moves the guest to another browser or the Home Screen app. Test: Safari to Home Screen on a real iPhone keeps the character.
- **Upgrade.** Test: attaching an email or passkey keeps the same character ID and all property. If that email already has an account, the player chooses; characters are never merged silently.
- **Email codes.** Ten-minute life, five guesses, one use, tied to the requesting browser. Also at most 20 wrong guesses per account a day: ten codes an hour with five guesses each would otherwise allow 1,200 tries, a 0.12% chance daily. Test: a sixth guess fails, the daily cap holds across new codes, and known and unknown addresses get the same reply.
- **Passkeys.** Optional, several per account, with names and removal. Test on real iPhones and Androids.
- **Sessions.** Random token, stored hashed, 90-day sliding life for signed-in players (guests follow the 400-day rule, or they would lose their character); a new token at sign-in and upgrade. WebSocket connections from other sites are refused. Test: "sign out everywhere" closes live game connections within 60 seconds.
- **Recovery.** Email code, or ten single-use recovery codes for passkey-only players. Changing email requires a recent sign-in, notifies the old address and blocks trading for 72 hours.
- **Abuse limits.** Turnstile before the first saved character and before sending email. Limit sends per address, network and day overall. Test: a scripted flood cannot exhaust the daily email quota, and signed-in players can still play when email is down.
- **Export and delete.** Test: export is a JSON file ready within 24 hours. Deletion has a seven-day undo, then clears live personal data. Deletions, bans and sign-outs are reapplied after every restore, including a D1 restore.

## Risks and traps

- **The Bank is a single point of failure.** If it is down, let people walk, talk and explore; queue rewards and refuse trades. Let nobody new into the Territory. A player put down there stays down and safe, and loses nothing, until the Bank answers. Let nobody new into the Territory. A player put down there stays down and safe, and loses nothing, until the Bank answers. Never let a zone guess a balance.
- **Slow calls inside a transaction.** Collect information first, then check and write without waiting. Other requests can slip in during any wait.
- **Rolling back code does not roll back data.** Each release must be able to read what the next one wrote, or be marked as one-way.
- **Automatic bans.** People may hold duplicated goods innocently. Freeze the goods first.
- **Locked archives and deletion rights conflict.** Put only random IDs in the ledger: no names, emails, chat or network addresses. Lock files for a fixed period, not forever.
- **Shared mobile networks.** Limits by network address alone will block innocent phone players. Add account and Turnstile signals.
- **Clearing cookies destroys a guest.** Say so plainly after about 20 minutes of play.
- **Everything sits in one Cloudflare account.** Keep a weekly encrypted copy with another provider, and protect the account with hardware keys.

## Not confirmed

- The starting daily email limit, and when sending will leave beta.
- Real Bank speed and row cost. Rows and bytes per operation are guesses.
- Whether an object restore can undo `deleteAll()`. Test it in staging.
- Current Safari and in-app browser behaviour. The WebKit sources date from 2020 to 2022; passkey reports are mostly from vendors.
- Whether Safari also caps cookies at 400 days, and whether our cookie is copied to the Home Screen app. Test on real phones.
- SimpleWebAuthn 14 running in Workers. Not tested.
- That EU data exports must be "machine-readable" (GDPR Article 20). This is from memory; the search did not return the text. JSON would meet it.
- How much trimming adds to a real bill. It depends on the final tables.
- How children's privacy law applies to chat and guest cookies. This needs legal advice.
- The *New World* points rest on press reports; no official technical account was found.

Checked: 2026-12-30, 59 claims checked, 11 corrected. Questions left open were then researched again from opened pages the same day.
