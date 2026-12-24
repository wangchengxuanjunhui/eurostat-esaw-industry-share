# -*- coding: utf-8 -*-
"""Validate key numbers, citations and revision items in Manuscript_draft_v0.2_submission.md (submission version)
against results_stage2.json, results_v02_addendum.json and
results_employment_denominator.json (round-009 candidate 1).

Offline, read-only. Prints FAILS count; exit 1 on any failure.
"""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
S2 = BASE.parent / "阶段2-Eurostat行业"
RES = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
ADD = json.loads((S2 / "results_v02_addendum.json").read_text(encoding="utf-8"))
EMP = json.loads((S2 / "results_employment_denominator.json").read_text(encoding="utf-8"))
TXT = (BASE / "Manuscript_draft_v0.2_submission.md").read_text(encoding="utf-8")

fails = []


def norm(s):
    return (s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-")
            .replace("\u00a0", " ").replace("  ", " "))


NTXT = norm(TXT)
K6 = ["A", "C", "F", "G", "H", "Q"]


def expect_text(phrase, label=""):
    if norm(phrase) not in NTXT:
        fails.append(f"missing phrase ({label}): {phrase[:90]}")


def pct(x):
    return f"{x * 100:.2f}%"


def pct0(x):
    return f"{x * 100:.2f}"


def pp(x):
    v = x * 100
    return f"{v:+.2f}" if v >= 0 else f"{v:.2f}"


def sgn(x, dec=2):
    v = round(x, dec)
    return f"{v:+.{dec}f}" if v > 0 else f"{v:.{dec}f}"


def rng(pair, scale=100, dec=2):
    return f"{pair[0] * scale:.{dec}f} to {pair[1] * scale:.{dec}f}"


# ---------- abstract and metadata ----------
m = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Key words", TXT, re.S)
assert m, "abstract block not found"
abstract = m.group(1)
n_words = len(abstract.split())
print("abstract words:", n_words)
if n_words > 200:
    fails.append(f"abstract too long: {n_words}")
kw = re.search(r"\*\*Key words:\*\*(.*)", TXT).group(1)
if len([x.strip() for x in kw.split(",") if x.strip()]) != 6:
    fails.append("keyword count != 6")
if "Submission version (v0.2)" not in TXT.splitlines()[0]:
    fails.append("header not Submission version (v0.2)")
if TXT.count("primary outcome") != 0:
    fails.append("primary outcome wording remains")
if TXT.count("pre-specified main comparison") != 4:
    fails.append(f"pre-specified main comparison count = {TXT.count('pre-specified main comparison')}")

# ---------- citations and references ----------
refs_block = TXT.split("## References", 1)[1]
ref_nums = [int(x) for x in re.findall(r"^(\d+)\. ", refs_block, flags=re.M)]
if ref_nums != list(range(1, 25)):
    fails.append(f"reference numbering not 1..24: {ref_nums}")
cite_tokens = re.findall(r"\[(\d+(?:[-,]\d+)*)\]", TXT)
seen = []
for tok in cite_tokens:
    parts = tok.split(",")
    for p in parts:
        if "-" in p:
            a, b = p.split("-")
            ns = range(int(a), int(b) + 1)
        else:
            ns = [int(p)]
        for n in ns:
            if n not in seen:
                seen.append(n)
if seen != list(range(1, 25)):
    fails.append(f"first-citation order is not 1..24: {seen}")
ih_self = sum(1 for x in ["Win KN", "Vyas H", "Ichihara G"] if x in refs_block)
if ih_self != 3:
    fails.append(f"Industrial Health self-citations != 3: {ih_self}")
if "23. Eurostat. Employed persons by economic activity" not in TXT or "24. von Elm E" not in TXT:
    fails.append("reference 23 (lfsa_egan2) or 24 (STROBE) missing")

# ---------- upstream assertions ----------
if RES["assertions_all_ok"] is not True or len(RES["assertions"]) != 72:
    fails.append("stage2 assertions not all ok or count != 72")
if ADD["assertions_all_ok"] is not True:
    fails.append("addendum assertions not all ok")
if EMP["assertions_all_ok"] is not True:
    fails.append("employment assertions not all ok")
print("employment assertions:", len(EMP["assertions"]))

# ---------- sample flow unchanged ----------
sf = RES["sample_flow"]
for key, stated in [("grid_country_years", 310), ("ge4_main", 268), ("ge4_main_countries", 31),
                    ("ge4_main_2024", 30), ("fat_main", 214), ("fat_main_countries", 28),
                    ("fat_main_2024", 23), ("fat_valid_2024", 30), ("fat_min20_2024", 24)]:
    if sf[key] != stated:
        fails.append(f"sample_flow.{key}: {sf[key]} != {stated}")
for phrase in ["310 potential country-years", "268 country-years in 31 countries, with 30 countries in 2024",
               "214 country-years in 28 countries, with 23 countries in 2024"]:
    expect_text(phrase, "sample flow")

# ---------- gate B wording items ----------
for phrase in [
    "Supplementary Table S1",
    "the aggregate published for the 27 EU member states in the same tables, used as published",
    "specified in the analysis plan",
    "not registered in a public trial registry",
    "Rows for O and N in Panel A are descriptive only and were outside the six-section testing family",
    "spans the 2020 break-in-series year",
    "reflecting exact zero values in a majority of countries",
    "Data availability:", "Code availability:",
    "unbalanced: all 31 countries contributed in at least one year",
]:
    expect_text(phrase, "v0.2 revision")
for phrase in ["the non-fatal manufacturing share fell by 1.80", "FAT construction share was 3.06 times"]:
    expect_text(phrase, "abstract")

# ---------- Table 7 numbers from employment JSON ----------
def table7_block(sev, y):
    cats = y[sev]["categories"]
    for c in K6:
        r = cats[c]
        row = (f"| {pct0(r['median_s'])} | {pct0(r['median_e'])} | "
               f"{pp(r['median_delta'])} ({rng(r['ci95_delta'])}) | "
               f"{r['median_R']:.2f} ({r['ci95_R'][0]:.2f} to {r['ci95_R'][1]:.2f}) | "
               f"{r['median_rate_100k']:.1f} | {r['pooled_rate_100k']:.1f} |")
        expect_text(row, f"T7-2024-{sev}-{c}")


table7_block("D_GE4", EMP["y2024"])
table7_block("FAT", EMP["y2024"])
expect_text("median of 0.258 (95% CI 0.241–0.268)", "T7-D-D_GE4")
expect_text("median dissimilarity index was 0.479 (CI 0.456–0.501)", "T7-D-FAT")

# pooled table 7 panel C
for sev in ["D_GE4", "FAT"]:
    cats = EMP["pooled_main"][sev]["categories"]
    for c in K6:
        r = cats[c]
        row = (f"| {sev} {c} | {pct0(r['median_s'])} | {pct0(r['median_e'])} | "
               f"{pp(r['median_delta'])} ({rng(r['ci95_delta'])}) | "
               f"{r['median_R']:.2f} ({r['ci95_R'][0]:.2f} to {r['ci95_R'][1]:.2f}) |")
        expect_text(row, f"T7-pooled-{sev}-{c}")

# 2024 FAT rates and paired ratios
expect_text("ratio 3.06, CI 2.39–3.54", "R F")
expect_text("ratio 3.11, CI 2.19–3.55", "R H")
expect_text("ratio 2.75, CI 1.63–4.99", "R A")
expect_text("ratio 1.44, 95% CI 1.34–1.64", "R C")
expect_text("ratio 1.71, CI 1.57–1.89", "R H ge4")
expect_text("ratio 1.63, CI 1.26–1.91", "R F ge4")
for phrase in ["2.14 for construction, 3.66 for agriculture and 1.72", "0.59, 0.55 and 0.14 for manufacturing",
               "the paired dissimilarity index was 0.479 for FAT and 0.249 for D_GE4, a difference of 0.210"]:
    expect_text(phrase, "paired ratio")

# ---------- Table 8 numbers from employment JSON ----------
for sev, n in [("D_GE4", 30), ("FAT", 23)]:
    p = EMP["paired_2015_2024"][sev]["categories"]
    for c in K6:
        r = p[c]
        ds = sgn(r["ds_median"] * 100, 2)
        ci_ds = rng(r["ci95_ds"])
        de = sgn(r["de_median"] * 100, 2)
        dd = sgn(r["ddelta_median"] * 100, 2)
        ci_dd = rng(r["ci95_delta_delta"])
        sig = f"{r['ddelta_sign_test_p']:.4f}"
        drate = sgn(r["drate_median"], 2)
        dR = sgn(r["dR_median"], 3)
        row = f"| {ds} ({ci_ds}) | {de} | {dd} ({ci_dd}) | {sig} | {drate} | {dR} |"
        expect_text(row, f"T8-{sev}-{c}")
        if r["n_pairs"] != n:
            fails.append(f"paired n {sev} {c} = {r['n_pairs']} != {n}")

# ---------- nonzero counts (addendum) ----------
nz = ADD["nonzero_2024_main"]
for phrase in ["16 of 30 countries for T and 15 of 30 for U",
               "8, 7, 7, 11, 10, 4 and 0 of 23 countries",
               "14 of 23 countries for human health and social work"]:
    expect_text(phrase, "nonzero note")
if nz["D_GE4"]["counts"]["T"] != 16 or nz["D_GE4"]["counts"]["U"] != 15:
    fails.append("addendum nonzero D_GE4 mismatch")
if nz["FAT"]["counts"]["Q"] != 14:
    fails.append("addendum nonzero FAT Q mismatch")

# --- Submission-version specific assertions ---
SUBMISSION_EXTRA = [
    "Submission version (v0.2)",
    "Chengxuan WANG1)",
    "School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China",
    "16263597@cumt.edu.cn",
    "ORCID: 0009-0002-9609-2968",
    "Ethics approval and consent to participate:** Not applicable",
    "Consent for publication:** Not applicable (no individual-level data)",
    "Data availability:** Eurostat ESAW tables hsw_n2_01 (DOI 10.2908/HSW_N2_01",
    "Code availability:** Analysis scripts",
    "https://github.com/wangchengxuanjunhui/eurostat-esaw-industry-share",
    "Competing interests:** The author declares no competing interests",
    "Funding:** This research received no specific grant",
    "Authors' contributions:** C.W. designed the study",
    "Acknowledgements:** None",
    "Use of artificial intelligence or AI-assisted technologies:** An AI-based assistant",
    "Reporting guideline:** The study is reported in line with the STROBE statement [24]",
]
for phrase in SUBMISSION_EXTRA:
    expect_text(phrase, "submission")
for ph in ["[To be confirmed]", "[To be completed", "remove before submission", "DRAFT v0.2",
           "internal review draft", "will be deposited", "to be finalised",
           "to be added in the submission version"]:
    if ph in TXT:
        fails.append(f"placeholder left: {ph}")


print("FAILS:", len(fails))
for f in fails:
    print(" -", f)
raise SystemExit(1 if fails else 0)
