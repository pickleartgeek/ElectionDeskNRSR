# Backtests
Run from this folder (needs node + playwright + python3 with numpy/scipy):

    node prep.js ../..                 # elections.json, demo.json, region.json
    node export_sh.js ../..            # sh.json   (census group shares from the app)
    node export_weights.js ../..       # appw.json (the app's real swing-geography weights)
    python3 bt1.py                     # swing geography variants, 2020<->2023
    python3 bt1b.py; python3 bt1c.py   # the app's real weights, and shrinkage sweep
    python3 bt2.py                     # runoff model: NRSR 2023 -> 2024 runoff
    python3 bt3.py                     # do demographic shifts explain real swings? (leave-one-region-out)
    (cd ../../.. && node site/tools/calibrate_projection.js 0.01,0.03,0.06 40 nrsr2023)   # election-night projection

Results and caveats: ../../BACKTESTS.md
