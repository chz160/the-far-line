# Audio and music research

Checked 30 December 2026. Most pages could not be opened, so linked facts come from search extracts of those pages. "Proposal" and "sum" mark our own choices and arithmetic. This is not legal advice.

## Decisions

1. **Put themes and standoffs on one grid: 100 BPM, 4/4, D minor, one shared chord loop.** A beat is 0.6 s, the same length as the server's tick. Region scores need not follow it, or the whole game will sound alike. They fade to a drone when a theme passes. *Sure of the sums; the composer must agree the key and tempo.*
2. **A human composer writes the 48 motifs. Agents build the player, tools and tests, not the tunes.** Tunes written by an AI tool, including note data from a coding agent, may have no owner. *Very sure for the US.*
3. **Mix recordings with note data.** Record lead phrases (whistle, trumpet) with real players. Play backing from note data through small sampled instruments we own. *Fairly sure; test by ear.*
4. **Ship each sound twice: stereo or mono Opus in WebM, and AAC in MP4.** Pick by decoding a tiny test file, not by asking the browser. Never put Opus in MP4. *Sure.*
5. **Cap decoded audio at 64 MB.** The earlier 32 and 48 MB caps did not fit the planned content. *The need for a cap is certain; the figure is a proposal to test on phones.*
6. **Respect the iPhone silent switch by default.** Offer a setting, "Play sound when my phone is on silent". *Sure.*
7. **The draw is a server time, not a sound.** Each phone starts its music early enough for the last note to be heard, and the cue seen, at that time. *Sure of the method; phone accuracy needs testing.*
8. **No reaction test in a standoff.** The last target the server received before the draw is the player's choice. Nobody has to press at the draw. This matches the vision and the server note. *Very sure: phones, headphones and people differ too much.*
9. **Pay for a small pilot first:** six motifs and one standoff piece. *Sure.*
10. **Budget sound effects and ambience as their own job.** They are not in the music sums below. *Sure.*
11. **The first town gets 1.5 MB of audio in all,** the same figure as the client note. *Fairly sure.*

## Findings

### Scheduling

- JavaScript timers can slip by [tens of milliseconds](https://web.dev/articles/audio-scheduling); the audio clock does not. The usual fix is to queue sound ahead: examples use a [0.1–0.15 s lookahead](https://ircam-ismm.github.io/webaudio-tutorials/scheduling/timing-and-scheduling.html).
- Proposal: queue music one bar ahead and change layers at bar lines. Danger stings and taps play at once.

### Sound delay

- `outputLatency` estimates the delay from the hardware, [including Bluetooth earbuds](https://web.dev/articles/audio-output-latency). iPhone Safari has it [from 18.4](https://caniuse.com/mdn-api_audiocontext_outputlatency). On iPhone it is [the system's own estimate](https://github.com/WebKit/WebKit/blob/main/Source/WebCore/platform/audio/ios/AudioSessionIOS.mm), which may be low: one developer saw [about 160 ms reported against 215 to 220 ms measured](https://developer.apple.com/forums/thread/679274) with AirPods 2 (a native app, seen as an extract). Always offer the player's own slider. On older iPhones, fall back to the player's own delay setting.
- Bluetooth delay is large. RTINGS measured true wireless earbuds on the SBC codec at an average of [259.8 ms](https://www.rtings.com/headphones/learn/research/latency). That is five products, about three years ago. iPhones normally use a different codec, AAC, which it did not measure. A 2019 test from tap to sound, touch delay included, gave [274 ms for the first AirPods, 178 for the second and 144 for AirPods Pro](https://www.macrumors.com/2019/12/23/airpods-pro-bluetooth-latency/).
- People notice sound about [45 ms early or 125 ms late](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf) against the picture. This is a 1998 television standard; most people accept up to about 90 ms early or 185 ms late.

### Unlocking sound and the silent switch

- Chrome suspends audio until the page calls [`resume()` after a user action](https://developer.chrome.com/blog/web-audio-autoplay). On iOS, use [`touchend`](https://bugs.webkit.org/show_bug.cgi?id=149367), not `touchstart`, which has [worked unevenly](https://developer.apple.com/forums/thread/23499).
- iPhone audio can become ["interrupted"](https://bugs.webkit.org/show_bug.cgi?id=273511). One reported fix is to [suspend and resume when the page is visible again](https://bugs.webkit.org/show_bug.cgi?id=276016), but [resume can hang](https://bugs.webkit.org/show_bug.cgi?id=281566). Then retry on the next tap, and finally rebuild the audio.
- Web Audio on iOS is "ambient": it [mixes with other apps but obeys the mute switch](https://bugs.webkit.org/show_bug.cgi?id=237322). Setting `navigator.audioSession.type = "playback"` ignores the switch, and may stop the player's own music. Only [Safari 16.4 and later](https://caniuse.com/mdn-api_audiosession_type) has it. The [background bug](https://bugs.webkit.org/show_bug.cgi?id=261554) was fixed in March 2024, so we treat it as reliable from iOS 18. Sound can still come back [marked as running but silent](https://bugs.webkit.org/show_bug.cgi?id=276687): check that the clock moves, and try again on the next tap. On iOS 27 the browser's own speech feature [silences Web Audio until a reload](https://bugs.webkit.org/show_bug.cgi?id=325274), so never use it.
- HTML `<audio>` elements [ignore the switch](https://bugs.webkit.org/show_bug.cgi?id=252746). Play everything through Web Audio, or half the game will stay audible on a silenced phone.
- iPhone Safari has [no web vibration](https://caniuse.com/vibration), so vibration can only be an extra on Android.

### Formats

- Opus in WebM was reported as [consistent across iOS and macOS from Safari 17.4](https://bugs.webkit.org/show_bug.cgi?id=238546). Another report says loading it [from a blob address still failed in 17.4](https://bugs.webkit.org/show_bug.cgi?id=245428). Fetch the file and decode the bytes, and test by decoding.
- Avoid Ogg. Safari has read it [since 18.4](https://developer.apple.com/documentation/safari-release-notes/safari-18_4-release-notes), but a report on 27.2 found it [cutting up to 44 ms from the start](https://bugs.webkit.org/show_bug.cgi?id=328809) of nearly every Ogg Vorbis file.
- Avoid multichannel Opus: an October 2026 WebKit report says a Safari 27.0 preview [refused all 16 test streams](https://bugs.webkit.org/show_bug.cgi?id=327697) in one decoding route. The same report says even stereo Opus in fragmented MP4 failed on iOS 18. Use one mono WebM file per layer.
- AAC adds silence at the start, [2,112 samples by Apple's old assumption](https://developer.apple.com/documentation/quicktime-file-format/appendix_g_audio_priming_handling_encoder_delay_in_aac.md) (44 ms at 48 kHz), and [other encoders differ](https://github.com/uupaa/AAC.js/wiki/EncoderDelay). Browsers don't agree on [trimming it](https://bugs.webkit.org/show_bug.cgi?id=337281) (one reporter, Safari 27.2 on a Mac), so use plain MP4 files, not fragmented ones, with an edit list and a short known silence at the start, and check the offset with a test click when the game loads. They have also had [looping](https://bugzilla.mozilla.org/show_bug.cgi?id=1669166) bugs. Never rely on a compressed file looping cleanly: overlap two copies, each with its own tail.
- Files can sit with the game. Cloudflare static files may be [25 MiB each](https://developers.cloudflare.com/workers/platform/limits/), and requests for them are [free and unlimited](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/), unless [Workers Caching](https://developers.cloudflare.com/workers/platform/pricing/) is turned on, when each is billed.
- Two Cloudflare defaults to handle. Browsers are told to [re-check every file each time](https://developers.cloudflare.com/workers/static-assets/headers/), so give audio files hashed names and a long cache rule. Static files also [do not support partial downloads](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/), which streaming through an `<audio>` element may need. Fetching whole short files avoids that.

### Memory

Decoded audio is [32-bit PCM](https://developer.mozilla.org/en/docs/Web/API/AudioBuffer), however small the download. Sums at 48 kHz:

| Sound | Decoded | Download at 64 kbps |
|---|---|---|
| 1 minute, stereo | 23.0 MB | – |
| 16 bars (38.4 s), mono | 7.4 MB | 307 KB |
| One two-bar motif with tail (6 s), mono | 1.15 MB | 48 KB |
| All 48 motifs, one instrument | 55 MB | 2.3 MB |
| All 48 motifs, six instruments | 332 MB | 13.8 MB |
| One lead for a whole theme (3 motifs) | 3.5 MB | 144 KB |
| Standoff, one motif each: 3 players × 6 recorded layers | 20.7 MB | 0.86 MB |
| Standoff, whole themes: 3 players × 3 motifs × 6 layers | 62.2 MB | 2.6 MB |

So never load the whole motif set, and record only the leads. Proposed budget, assuming five small instruments of eight 2-second notes and 30 seconds of loaded effects:

| Loaded at once | Travel | Standoff |
|---|---|---|
| Three mono 16-bar layers | 22.1 MB | 22.1 MB |
| Theme leads | 6.9 MB (own and one other) | 10.4 MB (three players) |
| Sampled instruments | 15.4 MB | 15.4 MB |
| Effects and ambience | 5.8 MB | 5.8 MB |
| **Total** | **50.2 MB** | **53.6 MB** |

Fade one region score out before loading the next: two at once would pass the cap.

WebKit's old iPhone soft limit was [840 MB per page process](https://bugs.webkit.org/show_bug.cgi?id=171944). A later WebKit report says [about 1.5 GB on most iPhones](https://bugs.webkit.org/show_bug.cgi?id=268816). Apple publishes no figure, and graphics must share it.

First-town download: score 0.92 MB, own theme lead 0.14 MB, two sampled instruments 0.26 MB, and 20 seconds of effects 0.16 MB: 1.48 MB in all. That is tight. Load the other instruments and effects later.

### Making 48 motifs fit

These are proposals; we found no published recipe.

- Split the 48 into 16 openings, 16 answers and 16 closings. One of each makes a theme: 4,096 themes from 48 phrases. By chance, some two players share a theme once there are about 75 of them, so lead instrument and rhythm must vary too.
- Each motif is two bars, over the same chords, within a tenth. Strong beats land on chord notes. Allow D natural minor only, with one agreed exception for the raised seventh.
- Leave space: no motif sounds for more than 60% of its length.
- There are 1,128 pairs and 17,296 trios of different motifs. But players can share a motif, and who sits in which register matters. That makes 48 × 48 × 48 = 110,592 cases. A script can check them all; a person listens to the worst.
- Adding layers and swapping sections [work well together](https://www.gamedeveloper.com/game-platforms/hybrid-horizontal-vertical-structure-for-game-music-composers-from-spyder-to-sackboy-gdc-2021-). We need both.

### A theme that grows with fame

The tune never changes; the arrangement does. Proposed fame steps: 0 whistle; 1 plucked guitar; 2 drum and bell; 3 bass and low strings; 4 trumpet doubles the tune; 5 full strings and a second line above.

The server sends only theme number, fame step and rough direction. In a crowd, the server picks one theme to play. A screen-edge mark shows the owner's emblem and direction.

### Three themes in a standoff

Three tunes at once is mud. Proposed form:

1. Bars 1–6: each player's opening motif alone for two bars, as the camera shows its owner. A whole theme lasts six bars (14.4 s), so three in full would take 43 s.
2. Bars 7 and 8: tunes trade phrases; the other two drop to backing.
3. From bar 9: all three play, in separate registers and stereo positions, using versions written for stacking. The song lasts 10, 12 or 14 bars (24, 28.8 or 33.6 s), so every bar from here can be followed by another or by the last one.
4. A bar of near silence, then one hard final note. **The start of that note is the draw.** A fading tail has no clear end.

Give each seat a fixed register (low, middle, high), so two trumpets never fight and players who share a motif stay distinct.

### Fair timing

- People's reactions vary too much to judge fairly. One study of only 14 people averaged [284 ms to sound and 331 ms to sight](https://coachsci.sdsu.edu/csa/vol191/shelton.htm). A large public web test reports a [median of 273 ms](https://insider-gaming.com/what-is-reaction-time-and-does-it-make-you-better-at-cs2-or-valorant/). Phones add their own delay.
- An earlier draft asked for a press within 400 ms. That fails ordinary players: 331 ms plus even 70 ms of phone delay is already 401 ms. It would hurt players with sound off, older players and many disabled players most. It also trusted press times sent by the phone, which a cheat can invent.
- If the owner wants a press for drama, make it optional and without effect on the result. If it must count, allow at least 1,000 ms and test it.
- Known music can be moved earlier. If headphones add 250 ms, start 250 ms sooner. A last-moment "draw" message could not fix this.
- Proposed sequence:
  1. The phone estimates server time from several small messages, trusting the fastest replies.
  2. The server sends start time and themes at least 3 s ahead.
  3. The server picks one of three song lengths and reveals it 4.9 s before the draw, just over two bars, and never earlier. The music queue works one bar ahead, so one bar's notice would arrive too late. The music and the camera must cope if it arrives as late as 3.3 s before.
  4. The visual cue follows server time. Sound is shifted to match it.
  5. The phone sends each target change. The server uses arrival time and confirms each one on screen.
  6. At the draw, the last target received stands. The shots then go one at a time in the hidden order (D16), without music. The result is shown after the last one.
- Someone on a slow connection loses the last fraction of a second for changing target. Show a "locked in" mark only when the server has confirmed it.
- A cheat can learn the ending about two bars early. The gain is small, since the closing bars tell everyone that the draw is near.
- On deployed Cloudflare Workers, `Date.now()` [moves only after input or output](https://developers.cloudflare.com/workers/runtime-apis/performance/). Test timing on a deployed copy.

### The visual cue

Proposal: a ring closes round the hand on the gun, one notch per beat. Three marks pulse with each player's notes. On the draw the ring snaps shut and the scene changes brightness once. Shape and movement carry the meaning, not colour. Never flash [more than three times a second](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html).

### Sampled or synthesised

- Synthesis is tiny. Plucked strings suit it, using [Karplus-Strong](https://theory.stanford.edu/~blynn/sound/karplusstrong.html) in an [AudioWorklet](https://developer.mozilla.org/docs/Web/API/Web_Audio_API/Using_AudioWorklet), away from the main thread. We found no phone speed figures.
- Use synthesis for wind, drones and perhaps plucked backing. Record whistle and trumpet, and wordless voice, sung by real people with signed rights (D49).

### Sound effects and ambience

The scope needs far more than music: 12 weapons, 10 enemy types, 8 animals, hooves, doors, weather, trains, crafting, menus and quiet background sound for each place. People and animals die here, so it also needs near misses, hits, wounds, falls and the noises of the dying, all wordless. A finishing scene needs the opposite: everything drops away, then one shot. See [death.md](death.md).

- Sonniss's free bundles may be [used in commercial games without credit](https://sonniss.com/gdc-bundle-license/). They may not be passed on as sound effects or used to train AI. The [2026 bundle is about 7.5 GB](https://bedroomproducersblog.com/2026/03/16/sonniss-gdc-2026-bundle/). Read the licence text before use and keep a dated copy.
- Give danger sounds priority over music, and limit how many play at once. In a crowd of 60, play only the nearest footsteps and hooves.
- Offer separate volumes for music, effects and ambience, plus a mono switch. Stereo position alone must never carry meaning: some players hear with one ear, and many phones are held with a speaker covered.

### Sample library licences

A finished mix is usually allowed. Separate layers and playable instruments often are not.

- Spitfire's licence [bars passing on products or derivatives](https://www.spitfireaudio.com/en-us/pages/spitfire-audio-end-user-license-agreement) for use in a sampler. Its support page [allows music for games](https://support.spitfireaudio.com/en/articles/11815239-are-spitfire-audio-sample-libraries-royalty-free-and-can-i-use-them-on-commercial-recordings) if players cannot record or export the sounds. Browser audio files are easy to copy, so ask in writing.
- Audiobro bars using its samples [in isolation in game soundtracks](https://audiobro.com/eula/) without another licence.
- [VSCO 2 Community Edition](https://versilian-studios.com/vsco-community/) is CC0 and includes trumpet. It is the safest ready-made source for the sampled instruments.

### Music from AI tools

- **Copyright:** the US Copyright Office says [prompts alone are not enough](https://copyright.gov/newsnet/2025/1060.html); human arrangement or changes can be protected. The Supreme Court [declined the main AI authorship case on 2 March 2026](https://ipwatchdog.com/2026/03/02/supreme-court-denies-thalers-latest-attempt-register-copyright-ai-generated-image/). Others might freely copy a fully generated theme.
- **Registration:** applicants must [disclose AI material that is more than minimal](https://www.federalregister.gov/documents/2023/03/16/2023-05321/copyright-registration-guidance-works-containing-material-generated-by-artificial-intelligence).
- **Tool terms:** Suno's help page calls paying users [the owner](https://help.suno.com/en/articles/2416769), but says ownership is [not the same as copyright](https://help.suno.com/en/articles/2746945). [New terms took effect in September 2026](https://suno.com/blog/suno-updates-tos) and tie commercial use to paid downloads. Changing terms are a weak base for a game's identity.
- **Lawsuits:** a Munich court ruled largely [against Suno on 31 July 2026](https://inquisitiveminds.bristows.com/post/102ngsl/gema-v-suno-munich-court-finds-ai-music-training-and-outputs-infringe-copyright), covering training and outputs. It can be appealed. Warner settled in November 2025. Universal and Sony [are still suing, and reportedly filed a second case in September 2026](https://www.razklinghoffer.com/suno-udio-lawsuits-explained/). No US court has ruled on fair use in these cases.
- **EU disclosure:** the rules [have applied since 2 August 2026](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act). Older tools had [until 2 December 2026](https://labs.cloudsecurityalliance.org/research/csa-research-note-eu-ai-act-article50-watermarking-deadline/) to mark their output. The Commission's guidelines, [published on 12 November 2026](legal.md#eu-ai-act), use [AI music resembling an existing artist's style](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ%3AC_202606005) as an example when discussing deepfakes in creative works. Generated music "in the style of Morricone" could therefore need a disclosure. Music written by a person does not.

### Working with a composer

Published prices vary widely, and several come from firms that sell these services:

| Item | Rough price |
|---|---|
| New freelancer | [$50–150 a finished minute](https://www.twine.net/blog/video-game-music-cost-guide/) |
| Indie rate, 2025 survey as reported by others | [median $407](https://www.twine.net/blog/game-composer-hourly-rates), [average $618](https://voxbooster.com/blog/game-audio-industry-statistics-2026) |
| Professional rate quoted by Berklee | [$1,000](https://online.berklee.edu/takenote/gaming-music-how-to-price-composition-work/) |
| Remote player, established | [$150–350 a song](https://orphiq.com/resources/session-musician-rates) |

Sum for v1: motifs 4 minutes, three region scores 8, standoff 3, danger 2, story 3. That is 20 minutes: about **$8,100 at $407**, **$12,400 at $618** or **$20,000 at $1,000**. Add $3,000–7,000 for 20 songs' worth of remote playing at $150–350. The range is about **$11,000–27,000**.

This leaves out sound effects, the extra arrangements for fame steps, separate layers, full rights and rush work, all of which can raise the price. Get real quotes.

The contract needs:

- Written transfer of all rights, plus "work made for hire" wording where valid. In the US a [written agreement is needed](https://www.copyright.gov/circs/circ30.pdf), and the label alone does not decide it. Where a score is not work made for hire, its author can usually end a US transfer after [about 35 years, whatever the contract says](https://uscode.house.gov/us/usc/t17/s203/). Morricone [won this right in 2019](https://loeb.com/en/insights/publications/2019/08/ennio-morricone-music-inc-v-bixio-music-group-ltd) for six film scores. This is a distant risk, not a reason to delay.
- The same transfer from every player.
- Separate layers, dry recordings, note files, tempo map and project files.
- Use in game, trailers and soundtrack; credit; revisions; stage payments.
- A promise of originality, a list of sample libraries, and no generated music without written consent.
- Any royalty society membership. ASCAP members can give a [direct licence](https://www.ascap.com/help/ascap-licensing); ask for one covering play in the game, and ask a lawyer about composers in other countries.

### Style against copying

- Common building blocks are hard to own. US appeals courts rejected claims over a [short repeating figure](https://law.justia.com/cases/federal/appellate-courts/ca9/20-55401/20-55401-2022-03-10.html) in 2022 and a [chord progression and its rhythm](https://law.justia.com/cases/federal/appellate-courts/ca2/23-905/23-905-2024-11-01.html) in 2024. The Supreme Court [declined the second case in June 2025](https://www.supremecourt.gov/docket/docketfiles/html/public/24-981.html).
- Closeness can still cost a lot. The "Blurred Lines" award of [about $5.3 million](https://law.com/2018/03/21/ninth-circuit-upholds-5m-blurred-lines-verdict-against-thicke-pharrell) was upheld in 2018.
- Safe brief: whistle, twanging guitar, trumpet, bells, long silences, slow build. Unsafe brief: "make it like this track". Avoid known melodies, the famous two-note howl and bar-by-bar structure. Keep dated sketches. Take advice before using Morricone's name in marketing.

## What v1 needs built

- **Sound start.** One tap unlocks sound. *Test: sound plays within 500 ms of the first tap on real iPhone and Android phones, and returns after a call, lock and app switch.*
- **Format check.** *Test: with Opus decoding forced to fail, AAC plays and no Opus music is downloaded.*
- **Bar scheduler.** *Test: over 10 minutes with 200 ms main-thread stalls, no note starts more than 5 ms off the grid in recorded output.*
- **Memory manager.** *Test: 30 minutes of travel and a standoff each stay under 64 MB of decoded audio.*
- **Audio budget.** *Test: the first town needs no more than 1.5 MB of audio, effects included. A second visit downloads none of it again.*
- **Theme data.** Three motif numbers, fame step, instruments. *Test: the same data sounds the same on two devices; a fame change starts at a bar line.*
- **Motif checker.** *Test: all 48 pass length, range and note rules; all 110,592 seatings are scored; the worst 50 are heard and signed off by a person.*
- **Approaching theme.** *Test: sound and edge mark appear on the same server event; with sound off, a tester names the direction 9 times in 10.*
- **Standoff music.** Three seats, three lengths, and a 4-bar piece (9.6 s) for the second draw. It starts after the last shot of the first. *Test: every length ends within 5 ms of its planned time in recorded output.*
- **Server clock and draw.** *Test: with 50, 150 and 300 ms simulated round trips and 0 or 250 ms audio delay, every target confirmed before the draw is the one used, and all three players see the same result.*
- **Sound delay setting.** Automatic value plus a tap-to-match slider, 0 to 400 ms. *Test: after setting it, sound and cue are within 45 ms early and 125 ms late, filmed on a phone with Bluetooth.*
- **Visual cue.** *Test: with sound off, testers say when the draw is coming as well as with sound on; reduced motion works.*
- **Sound settings.** Separate volumes, mono, silent-switch choice. *Test: choices survive a reload; the default is silent on a silenced iPhone, for every kind of sound.*
- **Effects and ambience.** A list of every sound in scope, with priorities and a limit on how many play. *Test: with 60 players nearby, a danger sound is always heard and its on-screen cue always seen.*
- **Rights log.** One entry per file: author, players, libraries, licence, AI use. *Test: the build fails if a sound has no entry.*
- **Pilot.** Six motifs, one standoff piece, placeholder backing. *Test: the owner hears all 20 trios of different motifs and approves before more is ordered.*

## Risks and traps

- Changing headphones mid-standoff changes the delay. Adjust the next note, never the draw.
- After a pause, rejoin at the current server time.
- Test the silent switch and sound delay on real phones, not emulators.
- Forty-eight motifs under strict rules can all sound alike. Vary rhythm and shape; the pilot must test whether people can tell them apart.
- A theme heard before its owner gives away position. Send it only when the player is meant to hear it, or cheats will read it early.
- Player-written "songs" are text with moderation. If players could enter notes, they could enter existing tunes. In v1, let them pick from our own motifs or leave songs silent.
- Placeholder AI music tends to stay. Block it from public builds.

## Not confirmed

- Links not re-checked in the second pass: the 0.1–0.15 s lookahead, Chrome's autoplay rule, the Federal Register registration rule, Karplus-Strong, AudioWorklet and the layering talk. We found nothing against them.
- How accurate `outputLatency` is with Bluetooth in iPhone Safari or on Android. No measurement was found.
- A safe decoded-audio limit on low-memory phones, or an official iOS page limit. The 840 MB and 1.5 GB figures are from WebKit bug reports.
- A current AAC support table. We expect wide support, but each target browser needs testing.
- That the "playback" setting is reliable from iOS 18. This is our reading of the bug reports.
- Whether the older WebKit bugs cited here are fixed. We saw extracts, not current status.
- Whether sound from AAC files is trimmed the same way in every browser. Probably not.
- The 2025 survey rates at source. We saw them quoted by others only.
- Suno's reported wording changes in December 2025, and the detail of the second lawsuit. Sources are secondary.
- Delay added by current phones between a touch and the server hearing of it.
- Prices for sound effects work. We found none we trust.
- How sample companies treat separate layers in a browser game. Ask each in writing.
- Whether a US game score always qualifies as a commissioned "work made for hire", and how authors' personal rights apply abroad. Ask a lawyer.
- Whether music in a browser game counts as public performance, any royalty society fees, and prices for whistlers.
- Whether a two-bar motif is long enough to be protected on its own.

Checked: 2026-12-30, 63 claims checked, 22 corrected. Questions left open were then researched again from opened pages the same day.
