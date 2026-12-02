"""Parse the draft study page as data (never executed) and write data.csv."""
import csv, json, re, sys
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit("usage: python3 -I extract.py <saved study page .html>")
SRC = Path(sys.argv[1])
html = SRC.read_text()
i = html.index("window.HF_DATA=") + len("window.HF_DATA=")
data, _ = json.JSONDecoder().raw_decode(html[i:])
rows = data["harness"]
assert len(rows) == 8, len(rows)
with open(Path(__file__).with_name("data.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["model", "harness", "metric", "value", "unit", "source_snippet"])
    for r in rows:
        snip = f'HF_DATA harness: {r["model"]} {r["harness"]} wh'
        w.writerow([r["model"], r["harness"], "gpu_wh_per_attempted_task", r["wh"], "Wh", snip])
        w.writerow([r["model"], r["harness"], "resolved", r["ok"], f'of {r["n"]} tasks', snip.replace(" wh", " ok")])
print("wrote", len(rows), "cells")
