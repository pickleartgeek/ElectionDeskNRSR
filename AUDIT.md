# Election Desk NRSR – code, UI and performance audit (v5.3)

Measured in headless Chromium (software rendering, no GPU), 1500×900, Wikipedia/Overpass blocked. Absolute numbers will be better on a real GPU; the before/after ratios are what matter. Scripts are in `tools/`.

## Performance

| Metric | Before | After |
|---|---|---|
| First results on screen | 1.9 s | 1.5 s |
| Long tasks (>50 ms) in first 3 s | 11 (max 690 ms) | 4 |
| Idle CPU, Explorer (4 s window) | ~480 ms (12 %) | ~17 ms |
| Idle CPU, Simulator | 431 ms | ~66 ms |
| Idle CPU after a finished count | 311 ms | ~22 ms |
| JS heap after a full count | 19 → 25 MB | unchanged (no leak) |
| Full-country `renderMap` (obce / okresy / kraje) | 29 / 72 / 66 ms | unchanged |
| Wheel-zoom frame rate | 48 fps | unchanged |

What was wrong and is fixed:
1. **Party carousel drew 12 maps at start-up**, each re-projecting ~67 000 vertices, even though it is below the fold. It now waits until it is near the viewport and shares one cached `Path2D` per municipality across all cards (build ≈ 17 ms instead of ≈ 200 ms per card).
2. **Skeleton shimmer ran forever** on 12 hidden elements (continuous style recalculation). It now only animates while a card is being painted, and stops after 6 cycles.
3. **Live panel re-ran its bootstrap every 450 ms after the count ended.** It now recomputes only when the count state, swings, election or language change.
4. **Forced reflow in `motion()`** (one `offsetTop` read per result row, interleaved with writes). Reads are batched first.
5. **Polling timers** (`syncTools` every 300 ms, `a11y` every 1.5 s) skip while the tab is hidden, and no longer rewrite the DOM when nothing changed.
6. **Network calls had no timeout.** Every Wikipedia / Wikidata call now aborts after 15 s so a stalled connection can't leave a loading state forever.
7. Dead code removed: confetti/"call" overlay (replaced by the projection screen), `skylineSVG`, `wikiPageImage`, and their CSS.

Known, not changed (and why):
- **Map zoom cost is rasterisation, not JavaScript.** Profiled during wheel-zoom: path building is ~30 ms of 4 s, while canvas raster flushes (`drawImage` of the land cache, stroke/fill) take ~3 s in software rendering. I tested the obvious levers: world-space `Path2D` caching would only save the ~30 ms; stroking just the coastline isn't possible because neighbouring municipalities don't share vertices (only 39 k of 64 k edges are unique); dropping the shadow blur while moving made no measurable difference. Real GPUs rasterise this far faster, so I left the renderer's structure alone.
- **`Path2D.closePath()` is slow in Chromium** (16–80 µs per call; ~14 k calls per zoom burst). Polygon rings are already closed, so the map, land silhouette and carousel now close them with an explicit `lineTo`. Visually identical, a small CPU saving rather than a visible speed-up.
- **Canvas snapshot copy per frame during counting** (`_snap`). Skipping it would make hover repaint the whole map; the current trade-off is fine on GPUs.
- **5.2 MB of election data is inlined in `desk/index.html`** (≈ 1 MB gzipped). Splitting it into a cacheable `.json` would help repeat visits but breaks opening via `file://` (fetch is blocked there).
- The remaining start-up long task (~680 ms) is parsing that JSON and decoding the geometry once.

## Code

- ESLint (`no-undef`, `no-redeclare`, `no-dupe-keys`, unreachable): **0 real errors** across all inline scripts, `polls.js` and `landing.js`. (`EDPolls` in `landing.js` is a deliberate cross-script global, guarded by `if(!window.EDPolls)`.)
- No `eval`, no `new Function`, no `http://` resources, no `console.log` left in.
- 66 `innerHTML` writes reviewed; every interpolated name/title/extract goes through `esc()`. One unescaped name in `polls.js` (tracker chips) is now escaped. Wikipedia links are built with `encodeURIComponent`.
- 24 unused locals remain (mostly leftovers from the original code base); harmless.
- 21 empty `catch` blocks, all around `localStorage` or best-effort network calls.

## UI / accessibility (axe-core 4)

| Page | Before | After |
|---|---|---|
| Desk, light theme | 5 rule failures (27 contrast nodes) | **0** |
| Desk, dark theme | 5 (30 contrast nodes) | **0** |
| Desk, 390 px mobile | 4 | **0** |
| Simulator panel | 98 unlabeled controls + 3 rules | **0** |
| Barometre / Coalition dialogs | no accessible name | **0** |
| Landing (desktop + mobile) | 3 | 1 |

Fixes: muted-text token darkened in light theme (3.1 → 5.2:1) and lightened in dark (2.8 → 5.7:1); white-on-blue active controls darkened in dark theme; party-initial chips pick black or white by luminance; winner text lightened when needed on dark; amber text darkened on light; every slider/number/select gets a name from its row; dialogs get `aria-labelledby`; results list is keyboard-scrollable; pinch-zoom re-enabled on mobile; heading levels no longer skip; home link name matches its visible text.

Remaining: the blue "ELECTION" wordmark on the light landing page is 2:1 (logotype, left as brand colour).
