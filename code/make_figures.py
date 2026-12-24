# -*- coding: utf-8 -*-
"""Make Figures 1-4 for the Eurostat ESAW hsw_n2_01/hsw_n2_02 industry manuscript v0.1.

All plotted values are read from the stage-2 outputs (results_stage2.json,
industry_panel.csv) and asserted against the manuscript values.
Outputs: figures/Figure1-4.{png,tif} (600 dpi, TIFF RGB LZW),
figures/figure_sources.json, figures/figure_captions.md.
"""
import json
import statistics as st
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

BASE = Path(__file__).resolve().parent.parent
ST2 = BASE / "阶段2-Eurostat行业"
HERE = Path(__file__).resolve().parent
OUT = HERE / "figures"
OUT.mkdir(parents=True, exist_ok=True)

res = json.loads((ST2 / "results_stage2.json").read_text(encoding="utf-8"))
panel = pd.read_csv(ST2 / "industry_panel.csv")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

BLUE = "#0072B2"
ORANGE = "#D55E00"
GREEN = "#009E73"
GREY = "#8C8C8C"
PURPLE = "#6A3D9A"
GOLD = "#9E7B00"

sources = {"manuscript": "Manuscript_draft_v0.1.md", "generated_by": "make_figures.py"}


def save(fig, name, meta):
    for ext in ("png", "tif"):
        path = OUT / f"{name}.{ext}"
        fig.savefig(path, dpi=600, bbox_inches="tight", facecolor="white",
                    pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
    plt.close(fig)
    im = Image.open(OUT / f"{name}.png")
    if im.mode != "RGB":
        im = im.convert("RGB")
        im.save(OUT / f"{name}.png", dpi=(600, 600))
    im.save(OUT / f"{name}.tif", dpi=(600, 600), compression="tiff_lzw")
    im = Image.open(OUT / f"{name}.tif")
    assert im.mode == "RGB" and im.info.get("compression") == "tiff_lzw"
    print(name, im.size, im.info.get("dpi"), im.mode, im.info.get("compression"))
    sources[name] = meta


def q1q3(v):
    sv = sorted(v)
    n = len(sv)
    return round(sv[int(0.25 * (n - 1))], 4), round(sv[int(0.75 * (n - 1))], 4)


# ---------- shared data checks against the manuscript ----------
assert len(panel) == 310 and panel["geo"].nunique() == 31
assert sorted(panel["year"].unique().tolist()) == list(range(2015, 2025))
assert int((panel["total_ge4"] > 0).sum()) == 304
assert int((panel["total_fat"] > 0).sum()) == 304
assert int(panel["valid_ge4"].sum()) == 304
assert int(panel["valid_fat"].sum()) == 304
assert int(panel["main_ge4"].sum()) == 268
assert int(panel["main_ge4_b_incl"].sum()) == 304
assert int(panel["main_fat"].sum()) == 214
assert int(panel["main_fat_b_incl"].sum()) == 244
assert int(panel["flag_b"].sum()) == 36
assert int(panel["fat_min20"].sum()) == 247
assert int(((panel["flag_b"] == 1) & (panel["year"] == 2020)).sum()) == 30

flow = res["sample_flow"]
assert flow["grid_country_years"] == 310 and flow["countries"] == 31
assert flow["ge4_total_pos"] == 304 and flow["fat_total_pos"] == 304
assert flow["ge4_valid"] == 304 and flow["fat_valid"] == 304
assert flow["ge4_main"] == 268 and flow["ge4_main_countries"] == 31
assert flow["ge4_main_2024"] == 30
assert flow["fat_main"] == 214 and flow["fat_main_countries"] == 28
assert flow["fat_main_2024"] == 23
assert flow["fat_valid_2024"] == 30
assert flow["fat_min20_2024"] == 24 and flow["fat_min20_pooled"] == 247
assert flow["flag_b_country_years"] == 36
assert flow["flag_b_by_year"] == {"2017": 2, "2019": 1, "2020": 30, "2022": 1, "2023": 2}
assert flow["flag_p_list"] == ["EL|2023"]

v_ge4 = panel[panel["valid_ge4"] == 1]
v_fat = panel[panel["valid_fat"] == 1]
assert int((v_ge4["unk_share_ge4"] > 0.2).sum()) == 0
assert int((v_fat["unk_share_fat"] > 0.2).sum()) == 3
assert int((v_fat["total_fat"] >= 20).sum()) == 247
assert int(((v_fat["unk_share_fat"] <= 0.2) & (v_fat["total_fat"] >= 20)).sum()) == 244
assert int(((v_ge4["unk_share_ge4"] <= 0.2) & (v_ge4["flag_b"] == 0)).sum()) == 268
assert int(((v_fat["unk_share_fat"] <= 0.2) & (v_fat["total_fat"] >= 20)
            & (v_fat["flag_b"] == 0)).sum()) == 214
assert int(((v_fat["unk_share_fat"] <= 0.2) & (v_fat["total_fat"] >= 20)
            & (v_fat["flag_b"] == 1)).sum()) == 30

y24 = res["y2024"]
assert y24["D_GE4"]["main"]["n_countries"] == 30
assert y24["FAT"]["main"]["n_countries"] == 23
assert y24["FAT"]["all_valid"]["n_countries"] == 30
for k, v in {"C": 0.2175, "G": 0.1263, "F": 0.1165, "H": 0.0921, "Q": 0.0803}.items():
    assert abs(y24["D_GE4"]["main"][k]["median"] - v) < 1e-9, (k, v)
for k, v in {"F": 0.2256, "H": 0.1600, "C": 0.1540, "A": 0.1139, "G": 0.0800}.items():
    assert abs(y24["FAT"]["main"][k]["median"] - v) < 1e-9, (k, v)

pool = res["pooled_main"]
assert pool["D_GE4"]["C"]["n"] == 268 and abs(pool["D_GE4"]["C"]["median"] - 0.2183) < 1e-9
assert abs(pool["D_GE4"]["G"]["median"] - 0.1209) < 1e-9
assert abs(pool["D_GE4"]["F"]["median"] - 0.1079) < 1e-9
assert abs(pool["D_GE4"]["H"]["median"] - 0.0928) < 1e-9
assert abs(pool["D_GE4"]["Q"]["median"] - 0.0781) < 1e-9
assert pool["FAT"]["F"]["n"] == 214 and abs(pool["FAT"]["F"]["median"] - 0.2257) < 1e-9
assert abs(pool["FAT"]["H"]["median"] - 0.1694) < 1e-9
assert abs(pool["FAT"]["C"]["median"] - 0.1476) < 1e-9
assert abs(pool["FAT"]["A"]["median"] - 0.1371) < 1e-9
assert abs(pool["FAT"]["G"]["median"] - 0.0778) < 1e-9

ann = res["annual_medians"]
assert ann["D_GE4"]["2015"]["n"] == 31 and abs(ann["D_GE4"]["2015"]["C"] - 0.2231) < 1e-9
assert abs(ann["D_GE4"]["2015"]["G"] - 0.1205) < 1e-9
assert abs(ann["D_GE4"]["2015"]["F"] - 0.1097) < 1e-9
assert abs(ann["D_GE4"]["2015"]["H"] - 0.0914) < 1e-9
assert abs(ann["D_GE4"]["2015"]["Q"] - 0.0740) < 1e-9
assert abs(ann["D_GE4"]["2015"]["A"] - 0.0340) < 1e-9
assert ann["D_GE4"]["2024"]["n"] == 30 and abs(ann["D_GE4"]["2024"]["C"] - 0.2175) < 1e-9
assert ann["FAT"]["2015"]["n"] == 26 and abs(ann["FAT"]["2015"]["F"] - 0.2041) < 1e-9
assert abs(ann["FAT"]["2015"]["H"] - 0.1541) < 1e-9
assert abs(ann["FAT"]["2015"]["C"] - 0.1613) < 1e-9
assert abs(ann["FAT"]["2015"]["A"] - 0.1101) < 1e-9
assert abs(ann["FAT"]["2015"]["G"] - 0.0785) < 1e-9
assert ann["FAT"]["2024"]["n"] == 23 and abs(ann["FAT"]["2024"]["F"] - 0.2256) < 1e-9
assert ann["D_GE4"]["2020"]["n"] == 0 and ann["FAT"]["2020"]["n"] == 0
assert res["sensitivity"]["year_2020"]["D_GE4"]["medians"]["C"] == 0.206
assert res["sensitivity"]["year_2020"]["FAT"]["medians"]["F"] == 0.2254

fm = res["fat_minus_ge4"]
assert fm["pooled"]["n_pairs"] == 214 and fm["pooled"]["n_countries"] == 28
assert fm["y2024"]["n_pairs"] == 23
for k, v in {"A": 0.0853, "C": -0.0822, "F": 0.1119, "G": -0.0504, "H": 0.0732,
             "Q": -0.0698}.items():
    assert abs(fm["pooled"]["by_cat"][k]["diff_median"] - v) < 1e-9, k
for k, v in {"A": 0.0756, "C": -0.096, "F": 0.1029, "G": -0.0545, "H": 0.0642,
             "Q": -0.0694}.items():
    assert abs(fm["y2024"]["by_cat"][k]["diff_median"] - v) < 1e-9, k
assert fm["pooled"]["by_cat"]["F"]["ci95"][:2] == [0.0819, 0.1484]
assert fm["y2024"]["by_cat"]["F"]["ci95"][:2] == [0.0648, 0.1558]

# 2024 main samples from panel (21-section denominator shares: share_*)
g24 = panel[(panel["year"] == 2024) & (panel["main_ge4"] == 1)].copy()
f24 = panel[(panel["year"] == 2024) & (panel["main_fat"] == 1)].copy()
assert len(g24) == 30 and len(f24) == 23
g24s = g24.sort_values("share_c_ge4").reset_index(drop=True)
f24s = f24.sort_values("share_f_fat").reset_index(drop=True)
assert g24s.iloc[0]["geo"] == "LU" and abs(g24s.iloc[0]["share_c_ge4"] - 0.0923) < 1e-4
assert g24s.iloc[1]["geo"] == "NO" and abs(g24s.iloc[1]["share_c_ge4"] - 0.0933) < 1e-4
assert g24s.iloc[-1]["geo"] == "CZ" and abs(g24s.iloc[-1]["share_c_ge4"] - 0.3728) < 1e-4
assert g24s.iloc[-2]["geo"] == "SK" and abs(g24s.iloc[-2]["share_c_ge4"] - 0.3582) < 1e-4
assert f24s.iloc[0]["geo"] == "NO" and abs(f24s.iloc[0]["share_f_fat"] - 0.0800) < 1e-4
assert f24s.iloc[-1]["geo"] == "HR" and abs(f24s.iloc[-1]["share_f_fat"] - 0.4583) < 1e-4
assert abs(float(g24["share_c_ge4"].median()) - 0.2175) < 1e-4
assert abs(float(f24["share_f_fat"].median()) - 0.2256) < 1e-4
assert abs(g24.set_index("geo").loc["HU", "share_c_ge4"] - 0.3439) < 1e-4
assert abs(g24.set_index("geo").loc["AT", "share_f_ge4"] - 0.1915) < 1e-4

# ---------- Figure 1. Sample construction flow diagram ----------
def box(ax, x, y, w, h, text, fc="#FFFFFF", ec="#333333", fs=9.0, weight="normal"):
    p = FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                       boxstyle="round,pad=0.02,rounding_size=0.18",
                       linewidth=1.1, edgecolor=ec, facecolor=fc)
    ax.add_patch(p)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, linespacing=1.5,
            fontweight=weight)


def arrow(ax, x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                 arrowstyle="-|>", mutation_scale=11,
                                 linewidth=1.1, color="#333333"))


fig, ax = plt.subplots(figsize=(6.8, 7.7))
ax.set_xlim(0, 10)
ax.set_ylim(0, 12.6)
ax.axis("off")

box(ax, 5.0, 11.55, 8.9, 1.45,
    "Eurostat ESAW hsw_n2_01 (D_GE4) · hsw_n2_02 (FAT)\n"
    "NACE Rev. 2, 21 sections · 31 European countries, 2015–2024\n"
    "310 potential country-years (31 countries × 10 years)",
    fc="#EAF2FA", fs=8.4, weight="bold")
arrow(ax, 5.0, 10.82, 5.0, 10.25)
box(ax, 5.0, 9.62, 8.9, 1.15,
    "Reported total > 0 and 21 NACE sections sum > 0 (valid)\n"
    "D_GE4: 304 · FAT: 304 (total not reported in 6 / 6 country-years)",
    fc="#FFFFFF", fs=8.4)
arrow(ax, 4.65, 9.04, 2.75, 8.50)
arrow(ax, 5.35, 9.04, 7.25, 8.50)
box(ax, 2.55, 7.80, 4.45, 1.18,
    "Unknown section share ≤ 0.20\nD_GE4: 304 country-years\nexcluded: 0",
    fc="#E8F5EF", ec=GREEN, fs=8.0)
box(ax, 7.45, 7.80, 4.45, 1.18,
    "Unknown section share ≤ 0.20\nFAT: 301 country-years\nexcluded: 3 (CZ 2018, NO 2022, DK 2024)",
    fc="#E8F5EF", ec=GREEN, fs=7.8)
arrow(ax, 2.55, 7.20, 2.55, 6.60)
arrow(ax, 7.45, 7.20, 7.45, 6.60)
box(ax, 2.55, 5.92, 4.45, 1.05,
    "Exclude break-in-series flag (b)\n36 flagged country-years excluded\n(30 in 2020, 6 in other years)",
    fc="#FBEEE6", fs=7.6)
box(ax, 7.45, 5.92, 4.45, 1.05,
    "≥ 20 fatal accidents: 244 country-years\n57 excluded below 20\n(247 without the unknown-share screen)",
    fc="#FBEEE6", fs=7.6)
arrow(ax, 7.45, 5.38, 7.45, 4.90)
box(ax, 7.45, 4.28, 4.45, 0.95,
    "Exclude break-in-series flag (b)\n30 flagged country-years excluded",
    fc="#FBEEE6", fs=7.6)
arrow(ax, 2.55, 5.38, 2.55, 3.65)
arrow(ax, 7.45, 3.80, 7.45, 3.65)
box(ax, 2.55, 2.95, 4.45, 1.32,
    "Main sample D_GE4\n268 country-years · 31 countries\n2024: 30 countries",
    fc="#E8F5EF", ec=GREEN, fs=8.4, weight="bold")
box(ax, 7.45, 2.95, 4.45, 1.32,
    "Main sample FAT\n≥ 20 fatal accidents, no break flag\n214 country-years · 28 countries\n2024: 23 countries",
    fc="#E8F5EF", ec=GREEN, fs=7.9, weight="bold")
ax.text(5.0, 1.30,
        "Break-in-series flag (b): 36 country-years — 2020 (30 countries), 2017 (DE, FR), 2019 (ES),\n"
        "2022 (FR), 2023 (EL, NO); Greece 2023 also carried a p flag in D_GE4. No flag in 2015 or 2024.\n"
        "In 2020 all 30 country-years were flagged, so the main sample retained none for either severity.\n"
        "Shares use the 21-section sum as denominator. The UK had no data from 2019 onward.\n"
        "2024 FAT exclusions from the main sample: 6 countries with < 20 fatal accidents\n"
        "(CY 5, EE 14, IS 5, LU 4, MT 4, SI 13) and DK (unknown share 31.25%).",
        ha="center", va="center", fontsize=7.0, color="#444444", linespacing=1.45)
save(fig, "Figure1", {
    "kind": "flow_diagram",
    "data": "industry_panel.csv (valid_ge4, valid_fat, main_ge4, main_ge4_b_incl, main_fat, main_fat_b_incl, flag_b, fat_min20) and results_stage2.json (sample_flow)",
    "nodes": {
        "potential_country_years": 310,
        "total_ge4_reported": 304,
        "total_fat_reported": 304,
        "valid_ge4": 304,
        "valid_fat": 304,
        "ge4_unknown_le_0.20": 304,
        "fat_unknown_le_0.20": 301,
        "fat_unknown_excluded": 3,
        "fat_ge20_after_unk": 244,
        "fat_ge20_only": 247,
        "ge4_main": 268,
        "fat_main": 214,
        "ge4_flag_excluded": 36,
        "fat_flag_excluded": 30,
        "main_ge4_countries": 31,
        "main_fat_countries": 28,
        "main_ge4_2024": 30,
        "main_fat_2024": 23,
        "flag_b_country_years": 36,
        "flag_b_2020_countries": 30,
    },
})

# ---------- Figure 2. Annual median industry share with IQR, main sample ----------
years = list(range(2015, 2025))
breaks = [2020]


def annual_stats(sev, flag, cats):
    d = panel[panel[flag] == 1]
    out = {"n": []}
    for k in cats:
        out[k] = {"median": [], "q1": [], "q3": []}
    for y in years:
        sub = d[d["year"] == y]
        out["n"].append(len(sub))
        ref = ann[sev][str(y)]
        assert len(sub) == ref["n"]
        for k in cats:
            if len(sub) == 0:
                out[k]["median"].append(None)
                out[k]["q1"].append(None)
                out[k]["q3"].append(None)
                continue
            vals = sub["share_" + k.lower() + ("_ge4" if sev == "D_GE4" else "_fat")].tolist()
            m = round(st.median(vals), 4)
            assert abs(m - ref[k]) < 1e-9, (sev, y, k, m, ref[k])
            q1, q3 = q1q3(vals)
            out[k]["median"].append(m)
            out[k]["q1"].append(q1)
            out[k]["q3"].append(q3)
    return out


g4a = annual_stats("D_GE4", "main_ge4", ["C", "G", "F", "H", "Q"])
fata = annual_stats("FAT", "main_fat", ["F", "H", "C", "A", "G"])
assert g4a["n"][0] == 31 and g4a["n"][-1] == 30 and g4a["n"][5] == 0
assert fata["n"][0] == 26 and fata["n"][-1] == 23 and fata["n"][5] == 0

fig, (axA, axB) = plt.subplots(2, 1, figsize=(7.0, 7.6), sharex=True,
                               gridspec_kw={"hspace": 0.30})
isbreak = np.array([y in breaks for y in years])
xx = np.array(years)

specs_a = (("C", BLUE, "o", "C Manufacturing"), ("G", ORANGE, "^", "G Wholesale and retail trade"),
           ("F", GREEN, "s", "F Construction"), ("H", PURPLE, "D", "H Transportation and storage"),
           ("Q", GOLD, "v", "Q Human health and social work"))
specs_b = (("F", GREEN, "s", "F Construction"), ("H", PURPLE, "D", "H Transportation and storage"),
           ("C", BLUE, "o", "C Manufacturing"), ("A", ORANGE, "^", "A Agriculture, forestry and fishing"),
           ("G", GOLD, "v", "G Wholesale and retail trade"))


def draw_panel(ax, stats, specs, sev, title, subtitle):
    for y in breaks:
        ax.axvspan(y - 0.42, y + 0.42, color="#EDEDED", zorder=0)
    for k, col, mk, lab in specs:
        s = stats[k]
        med, q1, q3 = np.array(s["median"]), np.array(s["q1"]), np.array(s["q3"])
        ax.errorbar(xx[~isbreak], med[~isbreak],
                    yerr=[med[~isbreak] - q1[~isbreak], q3[~isbreak] - med[~isbreak]],
                    fmt=mk + "-", color=col, ecolor=col, elinewidth=1.1, capsize=2.4,
                    markersize=3.8, linewidth=1.3, zorder=3, label=lab)
        m20 = res["sensitivity"]["year_2020"][sev]["medians"][k]
        assert med[5] is None and q1[5] is None and q3[5] is None
        ax.plot([2020], [m20], marker=mk, mfc="white", mec=col, markersize=5.2,
                linestyle="none", zorder=4)
    ax.plot([], [], marker="o", mfc="white", mec="#444444", linestyle="none",
            markersize=5.2, label="2020 separate sample (not connected)")
    ax.set_ylabel("Share of the 21-section total (proportion)", fontsize=8.6)
    ax.set_ylim(0.03, 0.39)
    ax.set_yticks(np.arange(0.05, 0.36, 0.05))
    ax.set_yticklabels([f"{v * 100:.0f}%" for v in np.arange(0.05, 0.36, 0.05)], fontsize=7.2)
    ax.tick_params(axis="y", labelsize=7.2)
    ax.grid(axis="y", color="#E0E0E0", linewidth=0.6)
    ax.set_title(title, fontsize=9.6, pad=22, loc="left")
    ax.text(0.0, 1.035, subtitle, transform=ax.transAxes, ha="left", va="bottom",
            fontsize=6.3, color="#333333")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0.995), frameon=True,
              framealpha=0.97, edgecolor="#D0D0D0", fontsize=5.9, ncol=3,
              borderpad=0.4, labelspacing=0.28, columnspacing=0.9)


draw_panel(axA, g4a, specs_a, "D_GE4", "A. Non-fatal accidents (D_GE4)",
           "2015 → 2024 median:  C 22.31% → 21.75% · G 12.05% → 12.63% · F 10.97% → 11.65% · "
           "H 9.14% → 9.21% · Q 7.40% → 8.03%")
draw_panel(axB, fata, specs_b, "FAT", "B. Fatal accidents (FAT)",
           "2015 → 2024 median:  F 20.41% → 22.56% · H 15.41% → 16.00% · C 16.13% → 15.40% · "
           "A 11.01% → 11.39% · G 7.85% → 8.00%")
axB.set_xlabel("Year (number of countries below each tick: D_GE4 / FAT)", fontsize=8.6)
axB.set_xticks(years)
axB.set_xticklabels([f"{y}\n{nd}/{nf}" for y, nd, nf in zip(years, g4a["n"], fata["n"])],
                    fontsize=6.2)
axB.set_xlabel("Year (number of countries in the main sample below each tick: D_GE4 / FAT)", fontsize=8.6)
fig.text(0.5, 0.008,
         "2020 (grey band): main sample n = 0 for both severities (all 30 country-years break-flagged); "
         "open markers show the 2020 separate sample (D_GE4 n = 30, FAT n = 24).",
         ha="center", va="bottom", fontsize=6.2, color="#555555")
save(fig, "Figure2", {
    "kind": "annual_distribution",
    "data": "industry_panel.csv (main_ge4, main_fat) and results_stage2.json (annual_medians, sensitivity.year_2020)",
    "years": years,
    "n_d_ge4": g4a["n"],
    "n_fat": fata["n"],
    "D_GE4": {k: {kk: [None if v is None else round(float(v), 4) for v in g4a[k][kk]]
                  for kk in ("median", "q1", "q3")} for k in ("C", "G", "F", "H", "Q")},
    "FAT": {k: {kk: [None if v is None else round(float(v), 4) for v in fata[k][kk]]
                for kk in ("median", "q1", "q3")} for k in ("F", "H", "C", "A", "G")},
    "separate_year": 2020,
    "separate_year_medians": res["sensitivity"]["year_2020"],
})
for sev, block in (("D_GE4", g4a), ("FAT", fata)):
    src_key = "D_GE4" if sev == "D_GE4" else "FAT"
    sources["Figure2"][src_key] = {k: {kk: [None if x is None else float(x) for x in v]
                                       for kk, v in block[k].items()}
                                   for k in block if k != "n"}

# ---------- Figure 3. Country-specific industry share, 2024 ----------
d3 = g24s
f3 = f24s
fig, (axa, axb) = plt.subplots(1, 2, figsize=(7.2, 7.4), sharex=True,
                               gridspec_kw={"width_ratios": [1.0, 0.82], "wspace": 0.28})

ypos = np.arange(len(d3))
axa.hlines(ypos, 0, d3["share_c_ge4"], color="#DCE7F1", linewidth=1.2, zorder=1)
axa.scatter(d3["share_c_ge4"], ypos, s=25, color=BLUE, edgecolor="white",
            linewidth=0.5, zorder=4)
med_c = float(d3["share_c_ge4"].median())
axa.axvline(med_c, color=BLUE, linestyle="--", linewidth=0.9, alpha=0.7, zorder=2)
axa.set_yticks(ypos)
axa.set_yticklabels(d3["geo"].tolist(), fontsize=6.4)
axa.set_xlim(0, 0.50)
axa.set_ylim(-0.7, len(d3) - 0.3)
axa.set_xlabel("Share of the 21-section total, 2024 (proportion)", fontsize=8.0)
axa.set_title("A. D_GE4 · C Manufacturing\nn = 30 · dashed line = median 21.75%", fontsize=8.6)
axa.grid(axis="x", color="#E0E0E0", linewidth=0.6)
axa.annotate("LU 9.2%", (0.0923, 0), textcoords="offset points", xytext=(6, 0),
             va="center", fontsize=6.2, color=BLUE)
axa.annotate("CZ 37.3%", (0.3728, len(d3) - 1), textcoords="offset points", xytext=(-6, 0),
             ha="right", va="center", fontsize=6.2, color=BLUE)

yposf = np.arange(len(f3))
axb.hlines(yposf, 0, f3["share_f_fat"], color="#F7E1D3", linewidth=1.2, zorder=1)
axb.scatter(f3["share_f_fat"], yposf, s=27, color=ORANGE, marker="D",
            edgecolor="white", linewidth=0.5, zorder=4)
med_f = float(f3["share_f_fat"].median())
axb.axvline(med_f, color=ORANGE, linestyle="--", linewidth=0.9, alpha=0.7, zorder=2)
axb.set_yticks(yposf)
axb.set_yticklabels(f3["geo"].tolist(), fontsize=6.4)
axb.set_xlim(0, 0.50)
axb.set_ylim(-0.7, len(f3) - 0.3)
axb.set_xlabel("Share of the 21-section total, 2024 (proportion)", fontsize=8.0)
axb.set_title("B. FAT · F Construction\nn = 23 · dashed line = median 22.56%", fontsize=8.6)
axb.grid(axis="x", color="#E0E0E0", linewidth=0.6)
axb.annotate("NO 8.0%", (0.0800, 0), textcoords="offset points", xytext=(6, 0),
             va="center", fontsize=6.2, color=ORANGE)
axb.annotate("HR 45.8%", (0.4583, len(f3) - 1), textcoords="offset points", xytext=(-6, 0),
             ha="right", va="center", fontsize=6.2, color=ORANGE)
for a in (axa, axb):
    a.tick_params(axis="x", labelsize=7.0)
    a.set_xticks(np.arange(0, 0.51, 0.1))
fig.suptitle("Country-specific industry share in 2024, ordered by country-specific share",
             fontsize=9.6, y=0.995)
save(fig, "Figure3", {
    "kind": "country_dot_plot",
    "data": "industry_panel.csv 2024 main_ge4 rows (30, share_c_ge4) and main_fat rows (23, share_f_fat)",
    "panel_A": {
        "metric": "share_c_ge4", "n": 30,
        "countries_ordered": d3["geo"].tolist(),
        "values": [round(float(v), 4) for v in d3["share_c_ge4"]],
        "median": round(med_c, 4),
        "min": ["LU", 0.0923], "max": ["CZ", 0.3728],
    },
    "panel_B": {
        "metric": "share_f_fat", "n": 23,
        "countries_ordered": f3["geo"].tolist(),
        "values": [round(float(v), 4) for v in f3["share_f_fat"]],
        "median": round(med_f, 4),
        "min": ["NO", 0.0800], "max": ["HR", 0.4583],
    },
})

# ---------- Figure 4. FAT minus D_GE4 difference by NACE section, pooled and 2024 ----------
names = {
    "A": "Agriculture, forestry & fishing",
    "B": "Mining & quarrying",
    "C": "Manufacturing",
    "D": "Electricity & gas supply",
    "E": "Water supply & waste",
    "F": "Construction",
    "G": "Wholesale & retail trade",
    "H": "Transportation & storage",
    "I": "Accommodation & food",
    "J": "Information & communication",
    "K": "Financial & insurance",
    "L": "Real estate",
    "M": "Professional & technical",
    "N": "Administrative & support",
    "O": "Public administration",
    "P": "Education",
    "Q": "Health & social work",
    "R": "Arts & recreation",
    "S": "Other services",
    "T": "Households as employers",
    "U": "Extraterritorial",
}
cats = sorted(res["categories"])
assert len(cats) == 21
fmp = fm["pooled"]["by_cat"]
fm24 = fm["y2024"]["by_cat"]
order = sorted(cats, key=lambda c: fmp[c]["diff_median"])
ypos = np.arange(len(order))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 7.8), sharey=True,
                               gridspec_kw={"width_ratios": [1.0, 1.0], "wspace": 0.08})


def plot_diff(ax, block, col, mk, title):
    for i, c in enumerate(order):
        d = block[c]
        med = d["diff_median"]
        ci = d.get("ci95")
        if ci is not None:
            ax.errorbar(med, i, xerr=[[med - ci[0]], [ci[1] - med]],
                        fmt=mk, color=col, ecolor=col, elinewidth=1.2,
                        capsize=2.5, markersize=4.8, zorder=4)
            hi, lo = ci[1], ci[0]
        else:
            ax.plot(med, i, marker=mk, color=col, linestyle="none",
                    markersize=4.8, zorder=4)
            hi = lo = med
        lab = "0.0" if abs(med * 100) < 0.05 else f"{med * 100:+.1f}"
        if med >= 0:
            ax.text(hi + 0.015, i, lab, ha="left", va="center", fontsize=5.9,
                    color="#333333")
        else:
            ax.text(lo - 0.015, i, lab, ha="right", va="center", fontsize=5.9,
                    color="#333333")
    ax.axvline(0, color="#333333", linewidth=0.9)
    ax.set_xlim(-0.25, 0.25)
    ax.set_xticks(np.arange(-0.2, 0.21, 0.1))
    ax.set_xticklabels([f"{x * 100:.0f}" for x in np.arange(-0.2, 0.21, 0.1)], fontsize=7.2)
    ax.set_title(title, fontsize=8.6)
    ax.grid(axis="x", color="#E0E0E0", linewidth=0.6)


plot_diff(ax1, fmp, BLUE, "o", "A. Pooled main sample\n214 paired country-years, 28 countries")
plot_diff(ax2, fm24, ORANGE, "D", "B. 2024\n23 paired country-years")
ax1.set_yticks(ypos)
ax1.set_yticklabels([f"{c} {names[c]}" for c in order], fontsize=6.6)
ax1.set_ylim(-0.6, len(order) - 0.4)
ax2.tick_params(axis="y", labelleft=False)
fig.text(0.5, 0.105, "FAT − D_GE4 difference in share (percentage points)",
         ha="center", va="bottom", fontsize=8.4)
fig.text(0.5, 0.012,
         "Points are median within-country-year differences (FAT minus D_GE4) in share of the 21-section total.\n"
         "Horizontal lines are country-cluster bootstrap 95% CIs, estimated for the six sections with tested differences (A, C, F, G, H, Q).",
         ha="center", va="bottom", fontsize=6.0, color="#555555", linespacing=1.4)
fig.subplots_adjust(bottom=0.19, top=0.90)
save(fig, "Figure4", {
    "kind": "paired_difference_by_category",
    "data": "industry_panel.csv paired main-sample country-years and results_stage2.json (fat_minus_ge4)",
    "pooled": {"n_pairs": 214, "n_countries": 28,
               "order": order,
               "diff_median": {c: fmp[c]["diff_median"] for c in order},
               "ci95": {c: fmp[c]["ci95"][:2] for c in order if "ci95" in fmp[c]}},
    "y2024": {"n_pairs": 23,
              "order": order,
              "diff_median": {c: fm24[c]["diff_median"] for c in order},
              "ci95": {c: fm24[c]["ci95"][:2] for c in order if "ci95" in fm24[c]}},
})

# ---------- figure_sources.json + figure_captions.md ----------
(OUT / "figure_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=1), encoding="utf-8")

md = (HERE / "Manuscript_draft_v0.1.md").read_text(encoding="utf-8").splitlines()
caps = [l for l in md if l.startswith("- **Figure ")]
assert len(caps) == 4, len(caps)
for i, c in enumerate(caps, 1):
    assert c.startswith(f"- **Figure {i}.**")
(OUT / "figure_captions.md").write_text(
    "# Figure captions (verbatim from Manuscript_draft_v0.1.md, L354–357)\n\n"
    + "\n\n".join(caps) + "\n", encoding="utf-8")

print("OK: figures written to", OUT)
