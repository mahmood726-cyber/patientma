"""Figures from data/results.json (written by analyze.py). matplotlib, 400 dpi, no random numbers."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parent.parent
R = json.loads((ROOT / "data" / "results.json").read_text())
OUT = ROOT / "figures"
NAMES = {"acute_coronary_syndrome": "Coronary disease", "heart_failure": "Heart failure",
         "atrial_fibrillation": "Atrial fibrillation or flutter", "hypertension": "Systemic hypertension"}
plt.rcParams.update({"font.size": 9})

# Figure 1: flow and denominators
f = R["flow"]
fig, ax = plt.subplots(figsize=(7.2, 6.4)); ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")


def box(x, y, w, h, text, fill="#ffffff"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc=fill, ec="#27394f"))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=8.5)


def arrow(x1, y1, x2, y2):
    ax.annotate("", (x2, y2), (x1, y1), arrowprops=dict(arrowstyle="->", color="#27394f"))


other = f["records"] - f["interventional"]
box(0.3, 8.6, 5.2, 1.1, f"Registry records retrieved: {f['records']:,}\n({f['records_cardiovascular_query']:,} 'cardiovascular' query "
    f"+ {f['records_added_by_condition_queries']:,}\nadded by condition queries)")
box(0.3, 6.6, 5.2, 0.9, f"Interventional studies: {f['interventional']:,}")
box(6.2, 7.7, 3.6, 0.8, f"Observational or expanded\naccess: {other:,}")
box(0.3, 4.7, 5.2, 0.9, f"Trials (not withdrawn): {f['trials']:,}")
box(6.2, 5.8, 3.6, 0.8, f"Withdrawn before\nenrolment: {f['withdrawn']:,}")
box(0.3, 2.8, 5.2, 0.9, f"Registered condition has an outcome list: {f['mapped']:,}")
box(6.2, 3.8, 3.6, 1.0, f"Other conditions:\n{f['not_in_listed_conditions']:,}\nNOT ASSESSED", fill="#f2f2f2")
box(0.3, 0.7, 5.2, 1.0, f"Analysed (denominator): {f['analysed']:,}", fill="#cfe3f5")
box(6.2, 1.9, 3.6, 0.8, f"No outcome measure\nregistered: {f['mapped_without_outcomes']:,}")
for y1, y2, mid in [(8.55, 7.55, 8.1), (6.55, 5.65, 6.2), (4.65, 3.75, 4.3), (2.75, 1.75, 2.3)]:
    arrow(2.9, y1, 2.9, y2); arrow(2.9, mid, 6.15, mid)
fig.savefig(OUT / "figure1_flow.png", dpi=400, bbox_inches="tight"); plt.close(fig)

# Figure 2: composition by condition
order = ["acute_coronary_syndrome", "heart_failure", "atrial_fibrillation", "hypertension"]
fig, ax = plt.subplots(figsize=(7.2, 3.6))
labels, rows = [], []
for c in order:
    v = R["by_condition"][c]; labels.append(f"{NAMES[c]}\n(n={v['n']:,})"); rows.append(v)
labels.append(f"All analysed trials\n(n={R['primary']['n']:,})"); rows.append(R["primary"])
y = list(range(len(rows)))[::-1]
left = [0] * len(rows)
for key, label, color, hatch in [("core", "At least one listed patient-important outcome", "#1f5f99", ""),
                                 ("surrogate_only", "Listed surrogate outcome(s) only", "#e8a33d", "//"),
                                 ("neither", "No keyword match", "#d9d9d9", "..")]:
    vals = [r[key]["pct"] for r in rows]
    ax.barh(y, vals, left=left, color=color, hatch=hatch, edgecolor="#333333", linewidth=0.5, label=label)
    for yi, l, v in zip(y, left, vals):
        if v >= 7:
            ax.text(l + v / 2, yi, f"{v:.1f}", ha="center", va="center", fontsize=8,
                    color="white" if key == "core" else "black",
                    bbox=None if key == "core" else dict(fc="white", ec="none", pad=0.6))
    left = [a + b for a, b in zip(left, vals)]
ax.set_yticks(y, labels); ax.set_xlim(0, 100); ax.set_xlabel("Trials (%)")
ax.legend(loc="upper center", bbox_to_anchor=(0.4, -0.18), ncol=2, frameon=False, fontsize=8)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.savefig(OUT / "figure2_by_condition.png", dpi=400, bbox_inches="tight"); plt.close(fig)

# Figure 3: by start period within condition
eras = ["Before 2000", "2000-2004", "2005-2009", "2010-2014", "2015-2019", "2020 onwards"]
fig, ax = plt.subplots(figsize=(7.2, 3.8))
for c, color, marker in zip(order, ["#1f5f99", "#b8442c", "#2e7d4f", "#7a4fa3"], ["o", "s", "^", "D"]):
    vals = [R["by_condition_era"][c].get(e, {}).get("core", {}).get("pct") for e in eras]
    ax.plot(range(1, len(eras)), vals[1:], marker=marker, color=color, label=NAMES[c])
ax.set_xticks(range(1, len(eras)), eras[1:]); ax.set_ylim(0, 80)
ax.set_ylabel("Trials with a listed outcome (%)"); ax.set_xlabel("Study start year")
ax.legend(frameon=False, fontsize=8, ncol=2)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.savefig(OUT / "figure3_by_period.png", dpi=400, bbox_inches="tight"); plt.close(fig)
print("figures written")
