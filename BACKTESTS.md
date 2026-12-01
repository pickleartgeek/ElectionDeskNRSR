# Model backtests (v5.14)

All numbers reproducible with `tools/backtests/`. RMSE/MAE are vote-weighted, in percentage points of a municipality's vote share, over ~2 890 municipalities.

## What can and cannot be tested
Only two parliamentary elections (2020, 2023) and two presidential ones (2019, 2024) exist in the data, and the parties only partly continue (Smer, SaS, SNS, KDH, Sme rodina, OĽaNO, PS-Spolu → PS+Demokrati; **new parties such as Hlas and Republika cannot be backtested**). So these tests measure the **geography** of a swing *given the true national result*. They do not test whether national numbers can be forecast (no historical poll archive in the data).

## 1. Simulator swing geography (2020 → 2023 and back)
Average over the 7 continuing parties; national result of each party given, error is only in where the change lands.

| model | 2020→2023 RMSE | 2023→2020 RMSE |
|---|---|---|
| no change (persistence) | 7.58 | 7.58 |
| uniform swing | 3.60 | **3.21** |
| proportional swing | 3.57 | 4.15 |
| **app model (swing geography on, default)** | **3.21** | 3.74 |

* The app's geography model beats uniform swing forward (−11 %) but **loses backward (+16 %)**. The gain is not robust; its parameters were tuned on 2020→2023, so the forward number is in-sample.
* Where it helps (both directions): PS 5.8→3.0 and 3.2→1.7, KDH, Sme rodina. Where it hurts: Smer (4.4→5.0 forward) and above all OĽaNO backward (7.2→12.9), where a 16-pt swing multiplied by a weight overshoots.
* Shrinking the weights halfway towards uniform (λ=0.5) gives 3.25 forward / 3.42 backward (avg 3.33, vs 3.40 uniform, 3.47 current). **Not applied**; the benefit is small and rests on two data points.
* Uniform swing is already 2× better than persistence, so the simulator's basic mechanics are sound.

## 2. Demographic shifts (the Simulator's per-group sliders)
Question: do census group shares predict where a real swing happened? Ridge regression of each party's 2020→2023 municipal change (after removing the national swing) on the 19 group shares, **leave-one-region-out** cross-validation.

| party | RMSE uniform | RMSE with group shifts (out-of-sample) | variance explained |
|---|---|---|---|
| SMER | 4.38 | 3.95 | 19 % |
| SaS | 1.08 | 1.08 | 0 % |
| SNS | 2.01 | 1.88 | 13 % |
| KDH | 2.68 | 2.43 | 18 % |
| Sme rodina | 2.51 | 1.98 | 38 % |
| OĽaNO | 7.70 | 5.04 | 57 % |
| PS-Spolu → PS+Demokrati | 5.84 | 2.97 | 74 % |

Average 31 % of the real geographic swing is explained out-of-sample, so the shift mechanism carries real signal. Caveat: groups are strongly collinear (education, religion, area), so individual fitted coefficients are not interpretable; only the combined pattern is.

## 3. Runoff model (NRSR 2023 voters → 2024 Pellegrini–Korčok runoff)
Using the default (illustrative) party affinities, no tuning:

| | national Pellegrini | municipal RMSE | winner right (municipalities / votes) |
|---|---|---|---|
| model | 55.8 % (actual 53.1 %, **+2.6 pp**) | 8.4 pp | 80 % / 73 % |
| model + true national shift | 53.1 % | 7.9 pp | 80 % / 84 % |
| "national share everywhere" | – | 13.6 pp | 85 % / 58 % |
| in-sample best-fit transfers (ceiling) | – | 4.8 pp | 92 % / 90 % |

It calls the right winner and the right regional pattern (corr 0.51), with a +2.6 pp bias toward Pellegrini. Caveats: the affinities are hand-set and may reflect hindsight; the model ignores turnout change between the 2023 election and the runoff. The best-fit transfers suggest OĽaNO and Szövetség voters were more Pellegrini-leaning than the defaults assume, but with collinear predictors this is only a hint.

## 4. Election-night projection (updated in v5.14)
Synthetic random-swing nights (40–80 per run, realistic small-places-first count order; real count order is not in the data). Share of final seat counts that fall inside the nominal 80 % interval, by how much of the count is in:

| reported | before (v5.13) | after (v5.14) |
|---|---|---|
| 0.5 % (15 places) | 43–46 % | 74–79 % |
| 1 % | 53–59 % | 86–88 % |
| 2 % | 67–68 % | 85–90 % |
| 5 % | 70–77 % | 82–85 % |
| 10 % | 79–81 % | 83–84 % |
| 25 %+ | 86–89 % | 86–91 % |

**Finding:** the model was overconfident early in the night (the user's impression was right). Only a few small, rural places are in at that point, and the model treated the big unseen cities as if they would swing like the villages (±9 %). Fix: all uncertainty is widened by `1 + 3·exp(−reported/80)`, which fades out by about 5 % of the count, and "majority" probabilities can no longer read 0 % or 100 % early (floor 4 % fading with the count). First-place probabilities are now well calibrated (events given 50 % happened 47–56 % of the time).
Remaining weakness: with few nights per bucket, tail majority probabilities (≈1–5 %) still occur a little more often than stated. Script: `tools/backtests/projection_reliability.js <path-to-parent-of-site> nrsr2023 60 0.03 3`.
