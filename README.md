# Election Desk NRSR

Static web project – no build step, no server needed. Open `index.html` (landing page) or `desk/index.html` (the app) straight from disk, or host the folder anywhere.

```
index.html            landing page (countdown, live polls, features, party-map carousel)
desk/index.html       the Election Desk app (map, simulator, demographics, path-to-victory, party carousel)
assets/polls.js       shared live-poll loader/parser (Wikipedia)
assets/landing.*      landing page styles, script, data
assets/maps, shots    generated party maps and screenshots used on the landing page
screenshots/          review screenshots (desktop, mobile, offline fallback)
```

## v3 changes
- Desk layout is horizontal: map + results rail on top, a tool dock below (simulator controls in four columns, parliament, live polls + tracker, demographic profile). Home button top-left.
- Polls: weighted (recency x sample size), tricube-kernel smoothed trend; PS–Demokrati joint list is kept as one entry (counted under PS in the simulator); tracker window with hover, replay and "apply this date".
- Map: only the 30 largest labels are drawn; the land rim no longer rebuilds on every pan/zoom frame.
- Census: education, urban/rural and nationality added as map layers, profile bars and simulator shift groups.
- Roads: area-scoped Overpass queries across four mirrors (POST then GET), motorways shown first, visible status/error toast, retry on re-click.
- Slovak UI now pulls Slovak Wikipedia text/descriptions (falls back to English marked "(EN)").

## What is live
- **Polls**: read at runtime from Wikipedia's "Opinion polling for the next Slovak parliamentary election" table (cached 3 h). `desk/index.html?polls=live` auto-applies them to the simulator.
- **Roads**: motorways/expressways from OpenStreetMap (Overpass) at runtime, with a schematic fallback labelled approximate.
- **Logos / photos**: Wikipedia API at runtime; initials when no image is found.
Without internet the app falls back to the 2023 result and says so.

## Notes
- The election date is not yet called; the countdown targets the last possible day (28 Sep 2027).
- Simulator and path-to-victory are illustrative models, not forecasts.
- Screenshots were produced with mocked poll data (illustrative numbers), not real polls.

## v4 notes
- Loader: CSS-only animated Slovakia dot map, theme-aware from first paint (early `<head>` script reads `electionDeskTheme` / system theme).
- Demography now works per municipality, district (okres) and region (kraj) with a level switch and rankings.
- PS + Demokrati merged in the simulator (toggle, default on); "Path to victory" apply is targeted (demographic top-3 predictors).
- Roads: multi-class progressive load with IndexedDB cache; check the browser console for `[roads]` if none appear.
- Grid backdrop from the landing page is used on the desk map; "Sčítané" banner fixed for light mode.
- Screenshots in `screenshots/v4_*` use mocked road/poll data.
- v4.1: Szövetség–Aliancia / Democrats Wikipedia titles fixed (was resolving to the Serbian party); polls panel folds PS+Demokrati when merged, cache bumped (edPolls2, 1 h); map keeps repainting the live count while panning.
- v4.2: Szövetség lookup no longer falls back to a text search that landed on the Serbian party (explicit page + Slovak title "Magyar Szövetség – Maďarská aliancia"); landing poll window uses the same smoothed numbers as the tracker, shown as party cards; hover no longer redraws the whole map; map modes ordered Kraje › Okresy › Obce › Body › Demografia, and clicking outside the selected okres/kraj selects that area as a whole; new "Mystery night" (random hidden result, revealed after the count) and "President: runoff" head-to-head simulator (illustrative, editable voter-transfer sliders).
- v4.3: emoji removed from buttons; a lone 'Democrats' column in the newest polls is treated as the joint PS–Demokrati list; poll cards/rows all fade the leader photo into the party colour, with party logo beside the name and a tonal logo watermark; logos now also come from Wikidata (P154) so OĽaNO / Szövetség resolve.
- v4.4: party logos back to Wikipedia page images (Wikidata only as fallback when none); Hlas leader is Matúš Šutaj Eštok; watermark logos use white-to-transparent high-contrast filter.
- v4.5: realistic swing geography in the simulator (toggle, default on; build/backtest.py = 2020→2023 backtest), PS+Demokrati folded in all poll views so landing/desk/tracker agree, SaS leader Gröhling, more candidate Wikipedia titles for KDH/Republika/Sme rodina logos on the landing page.
- v4.6: PREZ 2019 rounds 1 and 2 added as elections (real municipal results); 2019 results (Čaputová/Šefčovič/Harabin/Kotleba) added as political-geography predictors for the Voter DNA and swing model (2020→2023 backtest error 2.92→2.88 pp).
- v4.6.1: Čaputová is blue.
- v4.7: the desk results leaderboard uses the landing poll-card style (leader photo fading into the party colour, logo beside the name, tonal watermark; top 3 big, rest compact).
- v4.8: election-night show (live leaderboard FLIP + number tweening, lead-change flash and toast, seat pop, scanning map glow, pulsing LIVE, shimmering progress, 'Election called' band + confetti at the end; reduced-motion respected). UI sweep (tools/ui_sweep.js): fixed page-wide horizontal overflow from the party-map carousel below 1920 px, wrapping header under 1280 px, collapsed legend on phones.

## v4.9
- Projection screen replaces the old 'called' banner when the count finishes (hemicycle, results, possible majorities, re-run / close).
- Live probability panel during the count: who finishes first, bloc/coalition majority odds, seat ranges. Model estimate (bootstrap over counted municipalities by size group); presidential elections show win probability only.
- Live panel has three views: Nights (100-dot waffle of simulated election nights), Needle (lean dial gov vs opposition), Race (runners on a track).
- Mystery night now works in every election (2020 parliamentary, all presidential rounds use that election's own result as the baseline; live polls only for 2023). Count-time sweeping shine animations removed; top-3 leaderboard cards always use white text.

## v5.0
- Coalition builder (toolbar 'Koalícia'): tap parties, seats vs 76, minimal majorities, copy summary. Uses live seats during a count. Parliamentary elections only.
- Bellwethers (toolbar 'Barometre'): okresy ranked by average gap from the national result across the parliamentary elections in the data; click to select on the map.
- Count order option in the Simulator panel: Realistic (default; small places earlier, cities later, with noise), Smallest first, Random. Mystery night uses its seed so the order is reproducible.
- Live projection recalibrated: a shared uncertainty term for unreported places was added after a backtest (tools/calibrate_projection.js: `node calibrate_projection.js <values> <trials> <election>`). On random-swing nights the 80% seat ranges now contain the real result ~80-87% of the time (2023) and ~73% (2020), up from ~66%.
- Accessibility: visible focus rings, reduced-motion support (system setting + toolbar toggle), ARIA roles on dialogs/tabs, arrow-key tab navigation, Escape closes the new dialogs.
- v5.0 type system: three families only (Big Shoulders Display for headings/figures, Inter for text/buttons, JetBrains Mono for data labels); DM Sans removed from desk and landing.
- v5.0: removed redundant pre-headings (landing section kickers, desk level tag and duplicate election pill, dialog kickers, projection eyebrow); Mystery seed is now a small footnote.
- v5.0: landing hero date pill removed (the countdown already shows the date); desk breadcrumb hidden at national level and shown only when drilled down.
- v5.0 drill-down: breadcrumb, search and bellwether picks now move the map to the matching level (Slovensko → Kraje, kraj → Okresy, okres → Obce) so the next click keeps drilling; Esc steps one level up (municipality → okres → kraj → Slovensko) when no dialog is open. tools/drilldown_flow_test.js prints the flow.

## v5.1 - Barometers on the map
- New map layers (Demografia mode picker): 'Barometer · volebný' (gap from the national vote, 2020+2023) and 'Barometer · demografický' (root-mean-square z-distance of the population mix from the national mix, census 2021: age, religion, education, urban/rural, nationality). Available at obec / okres / kraj level, with legend, hover tooltip (score + raw gap) and a ranking panel. Score 100 = bellwether, 0 = 90th-percentile gap or worse.
- The Barometre dialog now has Electoral and Demographic tabs and a 'Show on the map' button.
- v5.1: landing hero shine rebuilt: it now sweeps only over the map (a masked copy of the map image) instead of a blended rectangle, so it renders correctly on mobile Safari/Chrome and when the page is opened from a local file.
- v5.1: barometer map layers now highlight only the most representative units (top 10 okresy / top 2 kraje / top 150 obcí) with an outline on top of the normal electoral map; the rest is dimmed. A legend button toggles back to the barometer colour ramp.
- v5.1: highlighted barometer units carry numbered name labels (rank · name); city labels are hidden in that view to avoid clashes.

## v5.2
- **Barometre**: new *Kombinované* tab (average of vote-pattern and demographic fit) and *Podľa strany* tab (how closely an okres tracks a chosen party's national share). Best okresy are outlined on the normal electoral map, the worst-fit ones in amber (toggle in the legend).
- **Live bellwether check** in the count panel: the 8 most representative okresy, how much of each is reported, who leads there; it only counts once ≥50 % of an okres is in.
- **Winner flips** (Simulator only): toolbar toggle highlights okresy where the current swing changes the winner against the real result, labelled "A → B". While counting it follows only the reported obce.
- **Party hover**: hovering a result card veils the map and labels that party's 8 strongest okresy with their share (hover devices only).

## v5.3 (audit)
Performance, code and accessibility audit: see `AUDIT.md`. Highlights: carousel maps are lazy and share cached paths, idle CPU is near zero, network calls time out after 15 s, axe-core reports 0 violations on the desk (light, dark, mobile, dialogs, simulator). Tools: `tools/perf_profile.js`, `tools/idle_cpu.js`, `tools/a11y_axe.js`, `tools/a11y_axe_dialogs.js`.

## v5.4 - data out of desk/index.html
- `desk/index.html` no longer embeds the ~5.7 MB of JSON. Data lives in `desk/data/`: `geo.js` (municipality geometry + okres/kraj hierarchy), `elections/<id>.js` (one file per election), `demo.js` (census 2021). They are plain `<script src>` files (not `fetch`), so the app still opens straight from disk.
- To add an election: put a file in `desk/data/elections/` that does `window.ED_DATA.elections["myid"] = {...}` (same shape as the existing ones) and add one `<script src>` line above the app script in `desk/index.html`. Picker order = script order.
- Map hover tooltip now uses the same swatch / name / % / gradient-bar rows as the results list.
- v5.4 polish: compact result rows (e.g. OĽaNO grey) keep dark text on their pale tint in light mode; results list fades out at the bottom to hint it scrolls.
- Tooltip demographics: mini bars per metric with a tick for the national average (computed once from the census data).

## v5.5 - UI pass
- **Phones:** header collapses to 3 rows (tools become a scrollable chip row), map is shorter so map + selection fit one screen, legend starts collapsed, fewer/smaller city labels.
- **Pinned card:** clicking/tapping a place pins a results card (top-right on desktop, bottom sheet on touch) with a "vs. national" delta toggle. The hover tooltip hides over the pinned place.
- **Results panel** now fills the column height on desktop. Legend has a title + subtitle.
- **Section nav** (Map / Results / Parliament / Polls / Demographics / Simulator / Party maps) with scroll-spy; "Build a coalition" button under the parliament chart.
- **Accessibility:** focus rings, skip link, aria-labels, arrow/Home/End/Enter on the results list, colour-blind palette toggle (eye icon, remembered).
- **Feel:** map cross-fades on election / mode / metric change; shared radii + shadows; motion button now an icon.
- **Offline:** `desk/sw.js` caches same-origin files (stale-while-revalidate) when served over http(s). Bump `V` in sw.js to flush it after a big release. Does nothing on file://.
- Party maps now sit directly under the map/results row (full width, above Parliament / Polls / Demographics) instead of at the very bottom; section nav order updated to match.
- Presidential runoff simulator is now "Prezidentské voľby 2029": search any person on Wikipedia (sk/en), party is read from Wikidata (current membership) and mapped to a voter-flow profile; independents/manual entries get a neutral profile; sliders stay editable. The "Prezident: súboj" button is now visible in every election, not only presidential ones.

## v5.8 — Simulator demographic shifts audit
- Audited per-party demographic shifts: engine maths verified against an independent reference (no noise, 100 % turnout).
- The displayed national effect now equals the real net change (includes renormalisation to 100 % and other active shifts). Previously it was a naive sum and could be several times too high.
- When PS and Demokrati are merged, the Demokrati chip is hidden (its shift had no effect); a note points to PS.
- Slider and number inputs are clamped to ±20 pp.
- Group shifts are additive across dimensions (age + religion + area …) by design.

## v5.9 — Active shifts strip (Simulator)
- New "Active shifts" panel above the party chips lists every non-zero demographic shift across all parties (current party first, others capped at 3 + "N more"). Click a party to edit it, × clears one shift, × at row end clears that party.

## v5.10 — Wider group shifts, richer Mystery night
- Demographic group shifts: number box now accepts ±100 pp (slider ±50). Previously ±20 meant a Hungarian shift could dent Szövetség by under 1 pp nationally, since the party takes ~60 % of Hungarian voters; −100 now removes the party from that group.
- Mystery night: 3–5 hidden demographic tilts (was 2), larger for nationality/religion, Szövetség tends to get a Hungarian-bloc tilt, never lands on the merged Demokrati chip, and the reveal card lists them.

## v5.11 — Full audit pass
- Seat allocation now follows the Slovak method (Droop/Hagenbach-Bischoff quota + largest remainders) instead of D'Hondt. Reproduces the official 2020 allocation exactly (OĽaNO 53, Smer 38, SR 17, ĽSNS 17, SaS 13, ZĽ 12). 
- Simulator: municipalities where every party is clamped to 0 by extreme swings fall back to real shares (previously those votes vanished; 8 % of national votes in the all-sliders-minimum case).
- Municipality counters showed 2 927 in places (one map polygon has no vote data); now 2 926 everywhere.
- Absolute mode shows the sum of entered shares and says when results are rescaled to 100 %.

## v5.12 — 2023 postal votes from abroad
- NRSR 2023 now includes the 57 856 valid votes from abroad (`abroad` key in `data/elections/nrsr2023.js`, folded into `national`). They count in national totals and seats only, are not on the map, and do not swing in the simulator. National shares now match the official ones (PS 17.96 %, Smer 22.95 %, Hlas 14.70 %) and seats match exactly: 42 / 32 / 27 / 16 / 12 / 11 / 10.
- Removed a wrong 9 % threshold for OĽANO 2023 (it was a single list, 5 % applies).
- The "no votes from abroad" note in the Parliament panel now only shows for elections without abroad data (2020, presidential).

## v5.14 — Live projection no longer decides too early
- Backtest showed 80 % seat intervals contained the final result only 43–59 % of the time with under 2 % of places counted. Uncertainty is now inflated early (`__ED_PROJ_A`=3, `__ED_PROJ_T`=80, fading by ~5 % reported); coverage is now 74–90 % at those stages. Majority probabilities are floored at 4 % early. Details in BACKTESTS.md.

## v5.15 — Compact live projection
- The "Kto skončí prvý / Kto zostaví väčšinu" panel was ~700 px tall (two 20×5 dot grids, intro text, bellwether grid) — three times the Results panel. Now ~350 px: each question is a single stacked bar, the explanation moved into a tooltip (ⓘ), bellwethers are a collapsed section, and the panel sits below the results instead of above them.
- New **Priebeh / Timeline** tab in the live projection: line chart of the top parties' national share as municipalities are counted, a strip underneath showing who led at each moment, and a one-line summary (number of lead changes, current gap). Built from the revealed prefix of the count order, so it also works when paused or after the count finishes.
- Escape now closes the final projection card (it previously only closed via the buttons).

## v5.16 – accessibility pass (WCAG 2.1 AA)
- `<html lang>` follows the SK/EN toggle; map canvases have `role=img` + labels; party-map carousel dots have names and a larger hit area.
- Modals (coalition, mystery reveal, projection final card, …) get `role=dialog`/`aria-modal`, a Tab focus trap, initial focus and focus return on close.
- Contrast: light party-colour result cards are darkened (white text ≥ 4.5:1), avatar initials choose ink by contrast, darker rank numerals, dark-theme nav pill and winner text.
- Layout no longer overflows at 320 px (dock grid is fluid on small screens).
- Known limit: automated checks only; no real screen-reader (VoiceOver/NVDA) pass yet. Remaining: avatar initials on a few mid-tone party colours (~4.3:1), brand wordmark (exempt as logotype).

## v5.17 – design critique pass
- Phones: language, theme and colour-blind toggles moved behind a "⋯" button; quick-action row has a wider fade.
- Icon-only controls (theme, colour-blind, motion, status dot) have tooltips and labels in SK/EN.
- Results below the top three share the card style (colour stripe, bigger percentages); the list fades at the bottom when more rows are below.
- Shared minimum control height (34 px; 40 px on touch screens), larger section-nav and label text.
- Wordmark colour intentionally unchanged.

## v5.18
- Phone map restored to a large focal size (≈64 % of screen height, 380–580 px); the hover tooltip no longer stacks over the tap card on touch screens.

## v5.19 – drill-down rebuilt
One rule: **what you see is what you click.** The map tab (Kraje / Okresy / Obce) decides the unit that is highlighted on hover, shown in the tooltip (with its aggregate results) and selected on click. After a click the map steps one tab finer (kraj → okresy → obce). Esc / breadcrumb / search go one level up and set the matching tab. Choosing a coarser tab zooms out to the matching area. Zooming and panning never change the selection.
- Breadcrumb, search and Esc keep the chosen map tab (view) untouched; only clicking the map steps it finer.
- Touch fix: a tap on the map used to fire twice (touch + the browser's follow-up mouse click) and drilled two levels at once; now one tap = one step.
- In the village (Obce) view, clicking a village outside the selected okres/kraj switches to that okres/kraj and keeps the view (no zoom to a single village); clicking inside still selects the village. Hover/tooltip show the same target.

## v5.20 – okrsky (polling districts)
- New data: `desk/data/okrsky/nrsr2023.js` – per-okrsok results (ŠÚSR tab03f) for the 630 municipalities with more than one okrsok (242 KB). Verified: okrsok rows add up exactly to the municipality results for all 2,926 municipalities × 25 parties.
- New panel "Okrsky" under Results when a municipality with several okrsky is selected (Explorer): one row per okrsok with a stacked party bar and the winner; click for the full okrsok results; breadcrumb gets an "Okrsok N" level, Esc goes back.
- Okrsok boundaries are NOT included (no public polygons found); this is a list/bars level only.

## v5.21 – okrsky boundaries (Levoča pilot)
- `desk/data/okrsky/geo_nrsr2023.js`: approximate okrsok polygons for Levoča (543292), reconstructed from OSM/MV SR address points + the official street list (Voronoi per address, unioned per okrsok, clipped to the municipality). Approximate – houses missing from the street list are ignored; only Levoča so far.
- Map draws these as another drill-down level under the municipality; list, hover and detail share the same per-okrsok results.
- Nitra (500011): 72 okrsky, `geo_nitra_nrsr2023.js`, built from the per-okrsok street list (2018 list, 71 okrsky, renumbered +1 from 57 to match 2023). Okrsky 56–57 (Janíkovce) are one zone (`grp`) with summed results.

## v6-alpha – okrsky for 15 towns, street lists + lookup
- Okrsky (polling-district) drill-down for: Levoča, Nitra, Petržalka, Žilina, Ružinov, Prešov, Martin, Trenčín, Levice, Trnava, Nové Mesto, Prievidza, Poprad, Zvolen, Považská Bystrica. Boundaries are APPROXIMATE (Voronoi of address points assigned via municipal street lists, clipped to the municipality); Nové Mesto uses the 2022 entrance register (exact address→okrsok).
- Okrsky are shaded by margin like the other map modes; map number labels removed (number shown in tooltip/panel).
- Side panel and hover card list each okrsok's streets (house-number ranges compressed) and polling place where known.
- Street lookup: pin button next to the search box switches to street/address mode (separate from municipality search).
- Municipality boundaries repaired (overlaps/gaps removed); border lines slightly thicker.
- Caveats: numbering assumed = NRSR 2023 for Levice (2022 list), Nové Mesto (2022 register), Považská Bystrica (2018 list), Žilina (2024 list); Nitra 56–57 and Martin 13–14 merged zones; Trnava okrsok 47 ("bez ulice") omitted; Poprad list OCR'd (house numbers partly unreliable); Levoča okrsky 7–9 street lists incomplete; address points without street names are skipped; okrsky not re-clipped to repaired outlines.

### v6-alpha additions (okrsky as simulator base unit)
- Bratislava-Staré Mesto added (34 okrsky, official 2023 notice) – 16 towns total.
- Simulator: municipalities are shifted exactly as before; for municipalities with okrsky, the municipality's weighted shift becomes every okrsok's universal shift (shares shifted additively, then raked so okrsky sum exactly to the municipality). Okrsky are the reveal unit; a municipality counts as reported only when its last okrsok has reported. Playback label shows `obce X / N · okrsky Y / M`. Selecting such a municipality in the simulator shows the okrsky layer/panel with its own counter ("31 / 79 okrskov sčítaných"); uncounted okrsky stay dark/pending.
- Okrsky panel now sits directly under the selection card; a "N okrskov · zoznam" chip on the map jumps to it. Selecting a town with okrsky frames the town more closely (pad 0.72); fly-to never zooms out unnecessarily. Municipality seam width eases from 0.85 px (overview) to the original 0.5 px at max zoom.
- Komárno added (33 okrsky; list dated 2022, numbering assumed = 2023) – 17 towns. Uncounted okrsky use the uncounted-municipality fill.
- Simulator "counted" bars in the selection card (all levels: Slovensko, kraj, okres, obec): municipalities reported and, wherever the selection contains okrsky, okrsky counted.
- Bratislava-Dúbravka (529389): 32 okrsky, **ESTIMATE** – street list is an unofficial AI-compiled one (unverified); the official 2018 PDF has 31 okrsky with different splits. 1,613 of 2,372 address points placed. Replace with the 2022 council decision list when available.
- Liptovský Mikuláš (510262): 32 okrsky from the official 2023 notice. List is by city part with súpisné čísla; matched by conscription number where listed, by street otherwise. Streets split between okrsky without numbers (1. mája, Borbisova, Jura Janošku, Ondrašovská) are assigned by nearest neighbour; Palučanská split at Demänovská. 5,392 of 8,569 points placed.
- Roads layer is now drawn above the okrsky layer when a town with okrsky is open.
- Košice-Západ (598224, 31), Humenné (520004, 26), Dunajská Streda (501433, 18), Lučenec (511218, 26), Bardejov (519006, 29): official 2023 lists. Humenné and Dunajská Streda lists use súpisné čísla (matched by conscription number); Lučenec's Rúbanisko blocks by building number. Roughly half of Lučenec's address points (no street name) are skipped.
- Piešťany (507440, 28) and Topoľčany (504998, 25): official 2023 lists; Topoľčany's is mostly by súpisné číslo.
- Bratislava-Rača (529354, 19; OCR of the scanned notice, diacritics restored by matching against address-point street names) and Bratislava-Vrakuňa (529338, 13; mayor's decision): official 2023 lists, address-point Voronoi; streets that did not exist in the address file are dropped.
- Archive: all official okrsky PDFs used for the boundaries are in `sources/okrsky/` with a `MANIFEST.md` (town, year, notes; files marked NOT used are for other elections).
- Camera: height-only window resizes (phone address bar) no longer re-frame the map, so your zoom is kept while viewing okrsky.
- Census 2021 extension (`desk/data/census2.js`, from SODB tables Z01_05/12/18/19): age bands, economic activity, employment status and occupation per obec, as counts appended to each obec's demographic row. They appear as demographic map layers, in the profile panel (sections fold), as simulator shift groups (sections fold) and as predictors in Path to victory. The 2019 presidential shares are no longer part of the Path-to-victory demographic model; they only feed the simulator's swing-geography model. Z01_07 (size classes) and Z01_16 (national row only) are not used.
- Map controls: the single mode row is split into a **layer** picker (Winner / Dots / Shift / Demographics) and a **level of detail** picker (Regions / Districts / Municipalities) that applies to the winner map and the demographic map alike. Dots and Shift are municipality-only, so the detail picker dims on them; pressing a level there returns to the winner map at that level. The old buttons remain in the page, hidden, as the engine.
- Detail picker now applies to every layer: Dots and Shift also draw at district and region level (dots at the vote-weighted centre of each unit, sized by votes; shift as the aggregated swing).
- Demographic metric picker: the long dropdown is replaced by a button that opens a two-step popover (category chips, then the metrics in that category). Default metric is now "Vek 65–74".
- Okrsky outlines: every okrsky layer was re-clipped to the repaired municipality outline (leftover slivers go to the neighbouring okrsok, so the zones add up exactly to the municipality). Okrsky seams now use the same colour as the municipality seams, and the extra dark municipality outline is not drawn over them. Also removed a stray "Petrzalka geodata" entry from Nitra's last okrsok street list.

- Tablet (641–1180 px): the map column fills the screen below the header/tab bar, so the whole map is in view without a little scroll.
- Poll tracker: tap/click/drag now PINS a date (it no longer resets to "latest" when the pointer leaves, which broke "Apply this date in simulator"); a "Latest" button unpins. Ranges 3M/6M/1Y/2Y/All (trend computed over ~4 years), chart height reduced in the desk.
- Presidential matchup revamp: the old always-on modal button is gone. A docked "Súboj o prezidenta" panel appears only in presidential elections. Base = real round-1 candidate votes per municipality; pick any two candidates; other candidates' voters transfer by slider (+ "stay home" slider). Default transfers = 50/50 blend of municipal-vote correlation with each finalist and an illustrative party-affinity prior (where the candidate has a party). Shows the actual runoff and model error when the pair matches the real runoff. "Show on the map" builds the synthetic round-2 election (`prez_matchup`) and switches to it. The old party-based hypothetical-2029 model remains behind the "Party model…" button.
- UX pass: phone map height capped (min(440px,112vw)); tab bar fades at the edge on phones; portrait-tablet map height capped; "Start" only scrolls the map into view on phones (≤640 px), not on tablets (map already in view).
- Header: new compact header on ≤900 px (2 rows, ~100 px instead of ~260 px on phones): home icon, one-line wordmark, election picker, ⋯; mode tabs on row 2; tools / language / theme / colour-blind behind ⋯. The ⋯ menu has a "Hlavička" switch (compact ⇄ classic, remembered; `?hdr=classic|compact` also works).
- Election night: counting now starts from the okrsky. Every polling district reports on its own clock (municipalities without okrsky data report as one unit), so cities fill in gradually. "Big-city polling districts report later" (default on; setting in the playback section and in the Mystery dialog) pushes cities' okrsky to the tail. Counted bars now show Kraje / Okresy / Obce / Okrsky wherever the current selection has more than one such sub-unit. Playback length slider now 5–300 s. "Voľby naslepo" opens a dialog with an adjustable night length (15 s–5 min, remembered) and the big-city option.
- Images / wiki: party logos now come from Wikidata (P154) first; a Wikipedia page image is used for a party only if it is itself a logo (so the Democrats page no longer shows Heger's photo). Landing page: one page per party (no cross-title fallbacks), same rule; people without an English page image fall back to Slovak Wikipedia, then Wikidata P18 (KDH's Majerský). Desk: KDH/Demokrati leaders added for NRSR 2023; cache key bumped to `edWiki5` (stale images are dropped). Profile/lead text is no longer cut by MediaWiki's sentence splitter (which broke at "Prof." / "SD."); it is trimmed client-side at a real sentence end (~640 chars). Not testable from the sandbox (Wikipedia blocked) — logic was verified with mocked responses only.
- Screenshots refreshed (landing `assets/shots/*.webp` and `screenshots/desk-*.jpg`: explorer, simulator, path, demographics, carousel, mobile). `polls.webp` / poll-tracker shots are unchanged (they need live Wikipedia data).
- Nové Zámky (503011, 31 okrsky) added (official SK/HU notice; address points). Smer/PS logos back to the Wikipedia page image (classic logos); Democrats logo = Commons "Logo of the Democrats (Slovakia).svg". Election night: city okrsky are now spread across the middle of the night (centre ~30–75 % of the count, mild lateness) instead of being pushed to the very end.

- **Priebeh for any selection**: during a simulation, choosing a region, district or a town with okrsky shows a party-% timeline (x = share of that selection's votes counted, plus a who-led strip); national keeps the Živá projekcia → Priebeh tab.
- **Counted bars / vote progress**: Hlasy bar plus a collapsible per-subunit progress list (regions → districts → municipalities → okrsky).
- Živá projekcia now has only the Noci and Priebeh tabs (Ručička and Preteky removed).
