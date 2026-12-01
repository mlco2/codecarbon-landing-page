"""Read data.csv, write energy-per-task.svg, .png and -dark.png (2x the viewBox width). Plain SVG, no matplotlib."""
import csv, math, subprocess
from pathlib import Path

here = Path(__file__).parent
rows = {}
for r in csv.DictReader(open(here / "data.csv")):
    rows.setdefault((r["model"], r["harness"]), {})[r["metric"]] = float(r["value"])
models = ["gpt-oss-120b", "qwen3.8-27b"]
vals = [v["gpu_wh_per_attempted_task"] for v in rows.values()]
assert max(vals) / min(vals) > 10  # justifies the log axis

W, H = 820, 600
L, R, T = 150, 250, 135
lo, hi = 0.6, 25
x = lambda v: L + (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * (W - L - R)
ticks = [1, 2, 5, 10, 20]
rh, gap = 34, 64  # row height, gap between panels
o = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="GPU watt-hours per attempted task by harness and model, log scale">
<style>
:root{{--bg:#fff;--ink:#1f2328;--ink2:#57606a;--grid:#e3e6ea;--dot:#2a6fdb;--ring:#fff}}
@media (prefers-color-scheme:dark){{:root{{--bg:#16191d;--ink:#e6e8eb;--ink2:#9aa3ad;--grid:#2c3238;--dot:#6aa6ff;--ring:#16191d}}}}
.t{{fill:var(--ink)}}.s{{fill:var(--ink2)}}.g{{stroke:var(--grid);stroke-width:1}}.d{{fill:var(--dot);stroke:var(--ring);stroke-width:2}}.l{{stroke:var(--dot);stroke-width:2;opacity:.35}}
</style>
<rect width="{W}" height="{H}" fill="var(--bg)"/>
<text x="16" y="30" font-size="21" font-weight="600" class="t">GPU energy per attempted task (Wh) by harness and model</text>
<text x="16" y="58" font-size="19" class="s">Pilot, n=5 tasks, 1 attempt. Log scale: values span 19x,</text>
<text x="16" y="82" font-size="19" class="s">so equal distances mean equal ratios.</text>''']
y = T
for m in models:
    n = len(models)
    items = sorted(((rows[(m, h)]["gpu_wh_per_attempted_task"], h, int(rows[(m, h)]["resolved"])) for (mm, h) in rows if mm == m))
    o.append(f'<text x="16" y="{y-14}" font-size="19" font-weight="600" class="t">{m}</text>')
    top, bot = y - 4, y + rh * len(items)
    for t in ticks:
        o.append(f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top}" y2="{bot}" class="g"/>')
    for i, (v, h, ok) in enumerate(items):
        cy = y + i * rh + rh / 2
        o.append(f'<text x="{L-12}" y="{cy+7:.1f}" font-size="19" text-anchor="end" class="t">{h}</text>')
        o.append(f'<line x1="{x(lo):.1f}" x2="{x(v):.1f}" y1="{cy:.1f}" y2="{cy:.1f}" class="l"/>')
        o.append(f'<circle cx="{x(v):.1f}" cy="{cy:.1f}" r="7" class="d"/>')
        o.append(f'<text x="{x(v)+13:.1f}" y="{cy+7:.1f}" font-size="19" font-weight="600" class="t">{v:.1f} Wh <tspan class="s" font-weight="400" font-size="19">{ok}/5 resolved</tspan></text>')
    y = bot + gap
ax = y - gap + 14
for t in ticks:
    o.append(f'<text x="{x(t):.1f}" y="{ax+18}" font-size="19" text-anchor="middle" class="s">{t}</text>')
o.append(f'<text x="{(L+W-R)/2:.0f}" y="{ax+46}" font-size="19" text-anchor="middle" class="s">Wh per attempted task (log scale)</text>')
o.append(f'<text x="16" y="{H-36}" font-size="19" class="s">Source: harness footprint study, draft (unpublished).</text>')
o.append(f'<text x="16" y="{H-12}" font-size="19" class="s">GPU Wh in the active window / 5 attempts. Failed attempts count in the Wh.</text></svg>')
svg = here / "energy-per-task.svg"
svg.write_text("\n".join(o))
# rsvg ignores CSS variables, so each PNG is rendered from a copy with that theme's values inlined
import re
head = o[0]
themes = {"": dict(re.findall(r"--(\w+):(#\w+)", head.split("@media")[0])),
          "-dark": dict(re.findall(r"--(\w+):(#\w+)", head.split("@media")[1]))}
for suffix, vals_ in themes.items():
    tmp = re.sub(r"var\(--(\w+)\)", lambda m: vals_[m.group(1)], svg.read_text())
    subprocess.run(["rsvg-convert", "-w", str(W * 2), "-f", "png", "-o", str(here / f"energy-per-task{suffix}.png")], input=tmp.encode(), check=True)
print("wrote", svg)
