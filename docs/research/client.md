# Phone browser client

Researched 30 December 2026. Web pages could be searched but mostly not opened, so forum and bug-tracker findings come from search extracts. Browser support comes from two published datasets I downloaded and queried: MDN browser-compat-data 8.1.14 and caniuse-lite 1.0.30001835, both dated 17 December 2026. Bundle sizes are our own builds, made twice. Items marked **(proposal)** are engineering judgement, not sourced fact.

## Decisions

1. **Ship on Three.js r188 `WebGLRenderer` (WebGL2). Do not ship WebGPU in v1.** WebGL2 reaches more phones, the build is roughly 75–100 KB smaller, and there are repeated desktop reports of the WebGPU renderer being slower with many meshes. *Sure: high.*
2. **Pin the exact Three.js version; upgrade only on purpose.** Releases remove and rename things, sometimes without a warning release. *High.*
3. **Use vertex colours, not textures, for the world.** It suits flat colour and removes most texture download and memory. *High.*
4. **Draw the whole crowd as one mesh with baked animation.** Sixty modular characters then cost two draw calls, one for colour and one for shadow. *Medium: prototype first.*
5. **Use one sun and one unfiltered shadow map; fix the sun angle within each zone.** Hard edges are the cheap option here. *Medium-high.*
6. **Design portrait first; support landscape fully.** iPhone cannot be forced into either. *High on supporting both; medium on portrait first, which is the owner's call.*
7. **Treat every trip to the background as a disconnect.** Reconnect with a full snapshot. Android Chrome now freezes a hidden page after one minute, not five. *High.*
8. **Treat 30 fps as a proper mode, and never draw faster than 60.** Step down automatically on slow frames, because phone browsers do not reveal temperature. *High.*
9. **The server owns pathfinding; the client only previews the route.** Start with a small walkable grid. The JavaScript library `navcat` is the fallback: it is small, but pre-1.0 with one maintainer. *Medium-high.*
10. **Haptics are an Android extra, never the only cue.** *High.*
11. **Vite 8, TypeScript 7, Oxlint, and plain HTML and CSS for the interface over the canvas.** Do not plan on ESLint's type-aware rules: `typescript-eslint` does not accept TypeScript 7. HTML gives real text input, selection and accessibility. *High.*
12. **Only a real phone can pass a performance check.** *High.*
13. **Support iOS 16.4+ and Chrome 111+, and show a plain message on anything older.** This is Vite 8's default build target and covers about 97% of tracked iOS Safari use. *Medium-high.*
14. **Prompt a guest to save their character before they install to an iPhone Home Screen.** Its storage is separate from Safari. Safari 17.2 and later copies cookies when the icon is made, so our sign-in may well carry over, but nobody has tested our kind of cookie and iOS 16 has no copy. *High on saving first.*

## Budgets

All proposals. "Low tier" is what the game falls to on a slow or hot phone. Counts include the shadow pass. Frame limits are 60 and 30 fps plus a few milliseconds for timer jitter. The scope's floor is 30 fps, so the earlier 50 ms (20 fps) fail line was too loose.

| | Normal | Low tier | Hard fail |
|---|---|---|---|
| Frame time, 95th percentile | 20 ms | 36 ms | Over 36 ms on low tier |
| Draw calls per frame | 100 | 60 | 150 |
| Triangles per frame | 250,000 | 120,000 | 350,000 |
| One character | 1,200 triangles, 28 bones | 500 triangles | 1,500 triangles |
| Rendered pixels | 1.3 million | 0.7 million | 1.6 million |
| Shadow map | 2048², every frame | 1024², every second frame | — |
| Game CPU work per frame | 6 ms | 10 ms | 12 ms |
| GPU memory, by our own count | 120 MB | 80 MB | 160 MB |
| JavaScript heap | 100 MB | 100 MB | 150 MB |
| Live zones | 1, plus 1 loading | same | 2 |

Download, compressed:

| | Budget |
|---|---|
| JavaScript before play | 450 KB |
| First town: geometry, collision, props | 2.5 MB |
| Characters, clothes and animation | 1 MB |
| First music and sound | 1.5 MB |
| Fonts, icons, text | 250 KB |
| **Total to walk in the first town** | **5.7 MB, rounded to 6 MB; CI fails at 8 MB** |
| Each later zone | 2.5 MB |

## Findings

### Renderer
- Three.js 0.188.0 was published on [21 December 2026](https://www.npmjs.com/package/three).
- WebGL2 works for 97.3% of tracked global use ([caniuse](https://caniuse.com/webgl2)). WebGPU is fully supported for 86.7% and partly for 3.2% ([caniuse](https://caniuse.com/webgpu)). On phones alone the figures are 99.9% and 92.9%, by our sum over the same data. That sum cannot see which Android graphics chips are excluded.
- WebGPU starts at iOS Safari 26, Chrome for Android 121 and Samsung Internet 25; Firefox for Android lacks it ([MDN data](https://github.com/mdn/browser-compat-data)). On Android it launched for [Android 12 with a Qualcomm or ARM GPU](https://developer.chrome.com/blog/new-in-webgpu-121). We found no later note widening that.
- About three quarters of tracked iOS Safari use is on version 26 or later ([caniuse-lite](https://www.npmjs.com/package/caniuse-lite)). Requiring WebGPU would shut out most of the rest.
- I built two minimal bundles with the same scene features and the glTF loader. WebGL: 667 KB raw, 138 KB Brotli. WebGPU: 1,111 KB raw, 235 KB Brotli. Rebuilding gave 135–136 KB against 212–231 KB, depending on the bundler, so the gap is 76–97 KB.
- An r183 report found WebGPURenderer used [about twice the CPU and had a 5–10 times slower first frame](https://discourse.threejs.org/t/webgpurenderer-2x-slower-cpu-and-5-10x-slower-first-frame-than-webglrenderer-on-many-mesh-scenes-r183-same-on-both-backends/91904) on a scene of about 4,000 meshes (9.7 ms against 4.5 ms). Our scene has far fewer, so this is weak evidence for us. I found no iPhone comparison.
- The direction of travel is WebGPU: r188 [removed several WebGL-only effects](https://github.com/mrdoob/three.js/wiki/Migration-Guide), including GTAOPass and SSRPass. We need none of them. It also changed how hemisphere and ambient light fall on Standard materials; Lambert materials avoid that. Keep custom shaders in one module so a later port is contained.

### Draw calls and geometry
- There is no authoritative phone budget. PlayCanvas suggests [100–200 draw calls for low-end mobile](https://developer.playcanvas.com/user-manual/optimization/guidelines/); one general Three.js guide says [ideally under 100](https://metadesignsolutions.com/blog/threejs-performance-optimization-best-practices).
- `WEBGL_multi_draw`, which makes `BatchedMesh` cheap, is in Chrome for Android 86+ and iOS Safari 15+, but not Firefox for Android ([MDN data](https://github.com/mdn/browser-compat-data)).
- **(proposal)** Merge static scenery into 32 m chunks by material. Use `InstancedMesh` for repeats: fences, cacti, graves. Aim for four world materials: opaque, cut-out, water, glow.
- Leave `powerPreference` at its default. On iOS 17.5.1 an iPhone 12 ran far slower with [`high-performance` plus antialiasing](https://bugs.webkit.org/show_bug.cgi?id=276959). The bug is marked fixed, so it is not a case against antialiasing. Still measure antialiasing on a phone.

### Hard black shadows
- Three.js r188 still has `BasicShadowMap`, an unfiltered type ([source](https://github.com/mrdoob/three.js/blob/dev/src/constants.js)). It matches the look and avoids the extra samples of soft shadows.
- **(proposal)** Cover a 48 m square centred on the player with 2048² texels: 2.3 cm each. Snap the shadow camera to whole texels, or edges will crawl.
- **(proposal)** Shadow on the ground can be pure ink. The unlit side of a character needs a slightly lifted tone, or faces and clothes vanish.

### Sixty people in different clothes
- Baking bone poses into a texture that the vertex shader reads is [an established crowd method](https://developer.nvidia.com/gpugems/GPUGems3/gpugems3_ch02.html). Three.js users trace the stock cost to [updating every bone on the CPU each frame](https://discourse.threejs.org/t/optimization-of-large-amounts-100-1000-of-skinned-meshes-cpu-bottlenecks/58196).
- Memory is small. With 28 bones at three half-float pixels each, a frame is 672 bytes. Twenty clips of 1.5 seconds at 20 frames per second take about 0.4 MB.
- **(proposal)** Give the crowd one vertex buffer with 60 fixed slots. When someone arrives, copy their body, hat, coat, trousers, boots and gun into a slot. A small data texture holds position, heading, clip, time and colours. All parts share one skeleton.
- This works without multi-draw. Its price is custom shader code for both the colour and shadow passes, and blending between only two clips.
- At 1,200 triangles, 60 characters are 72,000 triangles, or 144,000 with shadows. That is over half the normal budget, so distant characters need the 500-triangle version.
- For the standoff and finishing scenes, swap the two or three people in shot to ordinary skinned meshes for close-ups.
- **(proposal)** The dead need slots too: at most 12 bodies, lying still, and 30 flat blood stains. [death.md](death.md) says how long they stay.

### Memory
- We found no published iOS page limit. An Apple engineer's forum answer says it is not a set number and depends on device memory and load. Pages with heavy WebGL use [are killed and reloaded](https://bugs.webkit.org/show_bug.cgi?id=300782).
- Losing the graphics context after backgrounding was [fixed in iOS 17.1](https://bugs.webkit.org/show_bug.cgi?id=261313), and no open iOS 26 or 27 report of it was found. A separate [shader bug](https://bugs.webkit.org/show_bug.cgi?id=289601) was fixed in 18.5. Pages with many textures can still be [killed for memory](https://bugs.webkit.org/show_bug.cgi?id=300782), so handle a lost context and a full reload, and tell the player to restart the browser if it fails twice.
- Clearing a drawing target that nothing has drawn into (`invalidateFramebuffer`) [cost 4.1 ms a frame on Safari 27.0](https://bugs.webkit.org/show_bug.cgi?id=328158). It is fixed in the source, but the release is not known. Look for it when profiling.

### Heat and frame rate
- A 2020 paper says a phone can shed [about 3.5 W for long, while its chip can draw over 7 W](https://eprints.soton.ac.uk/439709/1/tus_accepted_paper.pdf). An older test on a 2015 phone saw games lose [up to about a third of their frame rate](https://arxiv.org/pdf/1904.09814) when throttled.
- Google's thermal case study used [lower resolution and a 30 fps minimum target](https://developer.android.com/stories/games/netmarble-got-adpf). Resolution cut heat most; shadows and textures mattered little. That supports lowering resolution first.
- Chrome [does not cap animation callbacks](https://bugs.webkit.org/show_bug.cgi?id=173434) at 60, so a 120 Hz Android phone may draw twice the frames we want. Skip frames to hold 60.
- The Compute Pressure API is absent from all four main phone browsers, and so are WebGL2 GPU timers ([MDN data](https://github.com/mdn/browser-compat-data)). Frame time is the only signal.
- WebKit [caps animation callbacks at 30 fps in Low Power Mode, on purpose](https://bugs.webkit.org/show_bug.cgi?id=215745) (2020 answer; we found nothing newer). Do not mistake that for overload and strip the graphics.

### Install, fullscreen and rotation
Support from [MDN data](https://github.com/mdn/browser-compat-data):

| | iPhone Safari | Chrome Android |
|---|---|---|
| Fullscreen for a game | No (iPad only) | Yes |
| Orientation lock | No | Yes |
| Manifest `orientation` | No | Yes |
| Manifest `display: fullscreen` | No | Yes |
| Install prompt event | No | Yes |
| Screen wake lock | Yes; home-screen apps from 18.4 | Yes |
| Vibration | No | Yes, after a tap (Firefox for Android: no) |

- The iPhone fullscreen request is unresolved: a March 2026 repeat was [merged into it](https://bugs.webkit.org/show_bug.cgi?id=310661), and a commenter found nothing in the Safari 27 beta notes.
- Since iOS 26, a site added to the Home Screen [opens as a web app by default](https://webkit.org/?p=17333). This is the only way to remove Safari's bars.
- Safari deletes script-written storage after [seven days without use of the site](https://webkit.org/tracking-prevention/). Home Screen apps are exempt. Cookies set by our own server [are not capped](https://bugs.webkit.org/show_bug.cgi?id=237350), unless the name is [aliased to a third party](https://bugs.webkit.org/show_bug.cgi?id=237474). Sign-in should use an HttpOnly cookie from the game's own domain.
- Home Screen apps keep their data [apart from Safari's](https://webkit.org/tracking-prevention/), but Safari 17.2 began [copying cookies when the icon is made](https://developer.apple.com/documentation/safari-release-notes/safari-17_2-release-notes). Assume other storage is not copied. After a copy, Safari and the app hold the same sign-in, and sites that treat a reused token as theft [sign the player out of both](https://bugs.webkit.org/show_bug.cgi?id=325412). Ours must accept two holders.

### Portrait or landscape
- Old School RuneScape's team said in 2022 that its landscape panels meant portrait [would need extensive redesign](https://oldschool.runescape.wiki/w/Update:Updated_Proposed_Mobile_UI_Changes). Starting from the narrow shape avoids that trap.
- **(proposal)** In portrait, put chat and actions in the bottom 40%, within one thumb's reach. Show the standoff as a letterboxed strip with controls below, and suggest rotating without requiring it.

### Connection and background
- iOS usually [suspends apps soon after they leave the screen](https://developer.apple.com/forums/thread/716118), and Safari's [sockets close with them](https://developer.apple.com/forums/thread/696310). One Safari 26.3 report found new sockets on return could [hang with no events](https://bugs.webkit.org/show_bug.cgi?id=308073) until the page reloaded. It used an unencrypted local server, so it probably does not affect us. Separately, one company saw iCloud Private Relay [cut long-lived sockets](https://bugs.webkit.org/show_bug.cgi?id=328953) for some players on iOS 17 to 27, rarely where the relay left through Cloudflare. So: a time limit on connecting, retries, our own heartbeat and a full refresh on return.
- Chrome on Android freezes hidden pages [after one minute since version 139; it was five](https://developer.chrome.com/release-notes/139). Android 15 also [blocks background network use after a minute](https://groups.google.com/a/chromium.org/g/blink-dev/c/NXZ_aTNzR2w).
- Cloudflare says to [reconnect with backoff and jitter and restore state](https://developers.cloudflare.com/durable-objects/best-practices/websockets/). Code updates are deferred for [up to 300 seconds](https://developers.cloudflare.com/durable-objects/best-practices/architecture-guidance/) waiting for an object to sleep. A zone that ticks constantly will not sleep, so expect a deploy to drop its players. The wait can be set [from 0 to 24 hours](https://developers.cloudflare.com/durable-objects/deployments/durable-objects-code-updates/), but it is best effort. Old zones can therefore meet new clients: put a protocol version in the first message.
- `setWebSocketAutoResponse` can [answer heartbeats without waking the object](https://developers.cloudflare.com/durable-objects/api/state/).

### Haptics
- An iPhone workaround using a hidden switch control was [reported as patched in iOS 26.5](https://unpkg.com/ios-haptics@3.1.1/README.md). The library's newer version 3.4.0 (19 December 2026) uses a variation and drops that warning. Either way it is a loophole Apple has tried to close. Do not build on it.

### Touch and pathfinding
- Bundled and compressed, `navcat` 0.5.0 (path, nearest point and slide functions) is 12 KB. `recast-navigation` 0.44.0 is 177 KB. Both were measured twice.
- **(proposal)** Tap to walk; tap a thing for its main action; hold 400 ms for a menu; one-finger drag to turn; pinch to zoom. A tap is under 10 px of movement and 300 ms. Show a marker within 50 ms, before the server replies, because the server's tick is 600 ms.
- **(proposal)** When targets overlap within 24 px, show a short list instead of guessing.

### Keyboard and chat
- `interactive-widget`, which controls resizing for the keyboard, works in Chrome for Android 108+ but only reached iOS in Safari 27.3 on 14 December 2026 ([MDN data](https://github.com/mdn/browser-compat-data)). The VirtualKeyboard API is not in Safari.
- Older iPhones need `visualViewport`. On iOS 26 its offset [sometimes stays wrong after the keyboard closes](https://developer.apple.com/forums/thread/800125). 26.1 fixed only part of it. Reports go on for [tabs](https://bugs.webkit.org/show_bug.cgi?id=297779) and for Home Screen apps [on 27.2](https://bugs.webkit.org/show_bug.cgi?id=329518) and [27.3](https://bugs.webkit.org/show_bug.cgi?id=336381), so reset the layout ourselves when the keyboard closes.

### Build and hosting
- Current versions: [Vite 8.4.6](https://www.npmjs.com/package/vite), needing Node 20.19+ or 22.12+; [TypeScript 7.1.2](https://www.npmjs.com/package/typescript).
- `typescript-eslint` 8.79.0 requires TypeScript below 6.1, and installing it beside 7.1.2 fails. We ran Oxlint 1.100.0 with `oxlint-tsgolint` 7.1.2000 beside 7.1.2: it caught an unawaited promise and a banned browser global. Vitest 5 and Cloudflare's Vite plugin 2.2.3 both accept Vite 8.
- Cloudflare's [default compression list](https://developers.cloudflare.com/speed/optimization/content/compression/) omits `model/gltf-binary` and `application/octet-stream`. Models may go out uncompressed unless we handle it. A [Compression Rule](https://developers.cloudflare.com/rules/compression-rules/) can add types on our own domain, but whether it works for these files is untested. Don't upload files that are already compressed with a `Content-Encoding` header: they are [compressed twice and arrive broken](https://github.com/cloudflare/workers-sdk/issues/17879). Packing models with meshopt makes this matter less.
- Static files default to [`max-age=0, must-revalidate`](https://developers.cloudflare.com/workers/static-assets/headers/); the file limit is [25 MiB](https://developers.cloudflare.com/workers/platform/limits/).
- After a deploy, an open page [may ask for files that no longer exist](https://developers.cloudflare.com/workers/versions-and-deployments/version-skew/).
- Static assets [ignore range requests](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/) and send the whole file. Fetch and decode music in full, or serve it through a Worker.

### Testing
- BrowserStack has run [Playwright on real iPhones in Safari](https://www.browserstack.com/press/browserstack-becomes-the-first-platform-to-enable-playwright-testing-on-real-ios-devices-with-safari) since June 2025. Price: a review site in April 2026 said [$199 a month](https://www.g2.com/products/browserstack/pricing) and BrowserStack's own page showed [$249 a month](https://www.browserstack.com/pricing?product=automate), both billed yearly. Too much for v1; use it only if a bug needs it.
- **(proposal)** Own two phones: a mid-range Android about three years old, and an iPhone 12 or 13. The iPhone 11 and later [run iOS 27](https://appleinsider.com/articles/26/06/08/ios-27-keeps-iphone-11-and-newer-compatibility), so one iPhone cannot cover older versions: leave it on its current version if it has iOS 26, and use a device cloud for the rest. Neither remote phones nor emulators can judge heat.

## What v1 needs built

- **Benchmark scene, before any content.** One town, 60 moving characters in different clothes, 12 bodies and 30 blood stains on the ground, shadows on. *Passes when both owned phones hold the "Normal" budget for 2 minutes and stay within the "Low tier" budget over 20 minutes.*
- **Crowd renderer.** *60 characters with 60 different outfits add at most 2 draw calls; an arrival costs under 4 ms.*
- **World chunk pipeline.** Source models to merged, vertex-coloured, compressed chunks. *CI rejects a zone over 2.5 MB or its triangle limit.*
- **Shadow system.** *Edges stay still while the player walks; the low tier halves the update rate.*
- **Quality governor.** Lowers resolution, then shadows, then crowd detail, then caps at 30 fps. Raises again only after 60 seconds. *A forced slowdown reaches each step in order without flicker; Low Power Mode triggers no graphics cut.*
- **Zone streaming.** Load the next zone near its border; free the old one after handoff. *After 30 zone changes, GPU memory by our count is within 5% of the third change.*
- **Context loss recovery.** *Forcing loss with `WEBGL_lose_context` restores the scene within 3 seconds; if restoring fails, the page reloads once into the same place, then asks the player to restart the browser.*
- **Connection manager.** Close on hide; reopen shortly after show; 4-second connect timeout; backoff with jitter; one automatic reload as a last resort. *Locking the phone for 10 seconds, 2 minutes and 10 minutes returns to play within 5 seconds of unlock on both phones, on Wi-Fi and mobile data. A client with an old protocol version reloads once instead of failing.*
- **Command numbering.** *A command resent after a reconnect never runs twice.*
- **Touch controls.** *An automated test covers tap, hold, drag and pinch; a drag never walks the player; every target is at least 48 px.*
- **Desktop controls.** Click to walk, right-click for the menu, drag or arrow keys to turn, wheel to zoom, Enter to chat, Escape to close. *Every v1 action works with mouse and keyboard alone, and with touch alone.*
- **Reduced motion.** *With the system setting on, the standoff camera and finishing scenes cut instead of swooping, with no shake, zoom or slow motion.*
- **Old or unusual browsers.** *Without WebGL2 or a new enough browser, the player sees a plain message, not a blank page. Links opened inside chat and social apps either work or offer "open in your browser".*
- **Path preview and server path.** *Tests on 1,000 random pairs per zone: the server never accepts an unwalkable route, and preview and result end at the same place.*
- **Chat box.** A real HTML input at 16 px or more. *The input and last 3 messages stay visible above the keyboard on iOS 18, 26 and 27.3 and on Android; closing the keyboard leaves no gap; Enter while composing text in another script does not send.*
- **Both orientations.** *Every screen passes screenshots at 360×640, 390×844, 844×390 and 1440×900, including safe areas; rotating mid-standoff loses no input.*
- **Install.** Manifest, icons, a small Android prompt, and iPhone instructions shown only after the first session. *The game is complete without installing. A guest is asked to save their character first, and an installed game opens to the same character after sign-in.* This is only a Home Screen icon for the web page. The game is a browser game (D61), not one people install.
- **Wake lock.** Hold it in play; release it when hidden or after 5 idle minutes.
- **Loading and caching.** Hashed file names cached for a year, compressed models, and a handler for Vite's `vite:preloadError`. *An old tab open across a deploy recovers with one reload.*
- **Performance readout and reports.** Frame time, draw calls, triangles and memory count, sampled anonymously by device class. *Appears in preview builds; CI checks draw calls and triangles.*

## Risks and traps

- **Disconnecting to escape a fight.** Backgrounding looks identical to pulling the plug. The server decides: the character stays for 60 seconds, and in the Territory it can be shot in that time ([server.md](server.md)). A phone call must not feel like theft, so say so at the gate.
- **Building content before the benchmark passes.** Character shape, bone count and chunk size are costly to change later.
- **Transparent layers.** Dust, smoke and cut-out foliage can cost more than all the geometry. Cap full-screen transparent layers at two.
- **Trusting `readyState`.** A dead socket can still [look open](https://developer.apple.com/forums/thread/719938). Use heartbeats.
- **Interface over canvas.** Moving names and speech bubbles as 60 HTML elements causes layout work. Draw names in the scene; keep HTML for panels.

## Not confirmed

- Real frame rates for this design on any phone. The budgets are starting points until the benchmark runs.
- WebGPU against WebGL speed on iPhones.
- Two crowd-animation sources (GPU Gems and the forum thread on bone cost) were not reopened in this check.
- An official iOS memory limit. A WebKit engineer said [1.5 GB for most iPhones](https://bugs.webkit.org/show_bug.cgi?id=268816) in March 2024.
- The forum page behind "not a set number": seen only as a search extract, without its address.
- Whether antialiasing is affordable at our resolution.
- Whether Chrome on Android really runs our game at 90 or 120 Hz; the evidence is bug comments.
- How sign-in behaves inside chat and social apps' built-in browsers.
- Whether our own sign-in cookie reaches the Home Screen app. Test on a real iPhone.
- How reconnecting and the keyboard behave on real phones with iOS 26 and 27. The bug reports are open, which is not proof that the fault still happens.
- Whether Workers static assets compress `.glb` files; the documented list suggests not. Check with one deployed file.

Checked: 2026-12-30, 65 claims checked, 17 corrected. Questions left open were then researched again from opened pages the same day.
