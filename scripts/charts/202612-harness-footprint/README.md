# Harness footprint study: energy-per-task chart

Regenerate (needs `rsvg-convert` for the PNG; no matplotlib needed):

    python3 -I extract.py <page.html>   # parses the saved draft page (as data, never executed) -> data.csv
    python3 -I chart.py     # data.csv -> energy-per-task.svg, energy-per-task.png and energy-per-task-dark.png (1600 px)

`extract.py` reads the `window.HF_DATA` JSON in the draft page (pass the saved page path; the page is not in this repo).

Caveats

- Pilot: 5 tasks, 1 attempt per cell. Differences between harnesses are not statistically tested.
- The source is a draft page written outside our organisation. Values are unreviewed.
- Metric is `wh`: GPU Wh in the active window divided by trials. Failed attempts are included. The draft also gives Wh per resolved task and an idle-subtracted figure; this chart uses neither.
- Log axis because values span 19x (0.92 to 17.4 Wh). Dots, not bars, since bar length on a log axis has no meaning.
- Models differ in size and GPU load, so compare harnesses inside one model, not across models.
- The SVG follows light/dark via `prefers-color-scheme`. The post uses the dark PNG, since the site is dark.
