# -*- coding: utf-8 -*-
"""round-009 候选 1 · ESAW 行业构成与严重度梯度（hsw_n2_01 & hsw_n2_02）阶段 2。

离线只读阶段 1 缓存：
  ../阶段1-Eurostat行业/_cache/hsw_n2_01_NR_all.json  (D_GE4，带 sex=T)
  ../阶段1-Eurostat行业/_cache/hsw_n2_02_NR_all.json  (FAT，无 sex 维)
产出：
  industry_panel.csv              310 国年 × 两严重度的计数/份额/UNK/旗标/主样本标记
  Table_S1_country_year_full.csv  310 国年 × 全列（含排除原因）
  results_stage2.json             主分析、国家整群 bootstrap、配对检验、敏感性、对账断言

口径：
  21 个 NACE 一级大类 A–U 合计为主分母；另报 UNK 份额与残差；
  官方 TOTAL 为分母的份额作为敏感性。
  valid: TOTAL > 0 且 21 类合计 > 0。
  main_ge4: valid + UNK 份额 <= 0.20 + 非 b 旗标年。
  main_fat: valid + UNK 份额 <= 0.20 + 非 b 旗标年 + TOTAL >= 20。
  b 旗标取两数据集并集（按国家年）；p 旗标单独记录。
  主配对 2015 -> 2024；同国同年 FAT - D_GE4 配对差。
"""
import csv
import json
import random
import collections
import statistics as st
from math import erf, sqrt, comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE_DIR = HERE.parent / "阶段1-Eurostat行业" / "_cache"
PANEL = HERE / "industry_panel.csv"
TS1 = HERE / "Table_S1_country_year_full.csv"
OUT = HERE / "results_stage2.json"
STAGE1_JSON = HERE.parent / "阶段1-Eurostat行业" / "stage1_industry_check.json"

SEC = list("ABCDEFGHIJKLMNOPQRSTU")
SEC_LABELS = {
    "A": "Agriculture, forestry and fishing",
    "B": "Mining and quarrying",
    "C": "Manufacturing",
    "D": "Electricity, gas, steam and air conditioning supply",
    "E": "Water supply; sewerage, waste management and remediation activities",
    "F": "Construction",
    "G": "Wholesale and retail trade; repair of motor vehicles and motorcycles",
    "H": "Transportation and storage",
    "I": "Accommodation and food service activities",
    "J": "Information and communication",
    "K": "Financial and insurance activities",
    "L": "Real estate activities",
    "M": "Professional, scientific and technical activities",
    "N": "Administrative and support service activities",
    "O": "Public administration and defence; compulsory social security",
    "P": "Education",
    "Q": "Human health and social work activities",
    "R": "Arts, entertainment and recreation",
    "S": "Other service activities",
    "T": "Activities of households as employers; undifferentiated goods- and services-producing activities of households for own use",
    "U": "Activities of extraterritorial organisations and bodies",
}
KEY = ["A", "C", "F", "G", "H", "Q"]          # 主检验类别（2024 主样本次序前五并集）
FAT_TOP = ["F", "H", "C", "A", "G"]           # 2024 FAT 前五（敏感性看点）
GE4_TOP = ["C", "G", "F", "H", "Q"]           # 2024 D_GE4 前五（敏感性看点）
YEARS = [str(y) for y in range(2015, 2025)]
SEV = ["D_GE4", "FAT"]
SEED = 20261223
B = 2000
B_PERM = 20000
UNK_MAX = 0.20
FAT_MIN = 20


# ---------------------------------------------------------------- 基础工具
def unpack_index(d):
    ids = d["id"]
    sizes = d["size"]
    strides = {}
    s = 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cat = d["dimension"][dim]["category"]
        idx = cat.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    return ids, sizes, strides, rev


def is_country(g):
    return len(g) == 2 and g.isalpha() and g.isupper()


def r4(x):
    return round(x, 4) if x is not None else None


def med(v):
    return r4(st.median(v)) if v else None


def q1q3(v):
    if not v:
        return None, None
    sv = sorted(v)
    n = len(sv)
    return r4(sv[int(0.25 * (n - 1))]), r4(sv[int(0.75 * (n - 1))])


def pctl(v, p):
    sv = sorted(v)
    if not sv:
        return None
    return r4(sv[int(p * (len(sv) - 1))])


def norm_cdf(z):
    return 0.5 * (1.0 + erf(z / sqrt(2.0)))


def cluster_boot_median_groups(groups, cats, seed=SEED, B=B):
    """groups: country -> list[dict(cat->value)]；整国重抽样，一次抽出的国家供所有 cat 复用。
    返回 {cat: [lo, hi, boot_median]}。
    """
    countries = sorted(groups)
    n = len(countries)
    out = {c: [] for c in cats}
    if n == 0:
        return {c: None for c in cats}
    rng = random.Random(seed)
    for _ in range(B):
        pick = [countries[rng.randrange(n)] for _ in range(n)]
        for c in cats:
            vals = []
            for g in pick:
                vals.extend(x[c] for x in groups[g])
            out[c].append(st.median(vals))
    return {c: [pctl(out[c], 0.025), pctl(out[c], 0.975), r4(st.median(out[c]))] for c in cats}


def wilcoxon_signed_rank(diffs):
    d = [x for x in diffs if x != 0]
    n = len(d)
    if n == 0:
        return {"n_nonzero": 0, "W_plus": None, "z": None, "p_two_sided": None}
    absd = sorted((abs(x), i) for i, x in enumerate(d))
    ranks = {}
    ties = []
    i = 0
    while i < n:
        j = i
        while j + 1 < n and absd[j + 1][0] == absd[i][0]:
            j += 1
        avg = ((i + 1) + (j + 1)) / 2.0
        sz = j - i + 1
        if sz > 1:
            ties.append(sz)
        for k in range(i, j + 1):
            ranks[absd[k][1]] = avg
        i = j + 1
    W = sum(ranks[i] for i, x in enumerate(d) if x > 0)
    mu = n * (n + 1) / 4.0
    var = n * (n + 1) * (2 * n + 1) / 24.0 - sum(t * (t * t - 1) / 48.0 for t in ties)
    if var <= 0:
        z = 0.0
        p = 1.0
    else:
        z = (W - mu) / sqrt(var)
        p = 2.0 * (1.0 - norm_cdf(abs(z)))
    return {"n_nonzero": n, "W_plus": round(W, 2), "n_ties": len(ties),
            "z": round(z, 3), "p_two_sided": round(min(1.0, p), 4)}


def sign_flip_permutation(diffs, seed=SEED, Bp=B_PERM):
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = sum(diffs) / len(diffs)
    rng = random.Random(seed)
    n = len(diffs)
    ge = 0
    for _ in range(Bp):
        s = 0.0
        for x in diffs:
            s += -x if rng.random() < 0.5 else x
        if abs(s / n) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (Bp + 1), 4)}


def sign_flip_permutation_median(diffs, seed=SEED, Bp=B_PERM):
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = st.median(diffs)
    rng = random.Random(seed + 1)
    n = len(diffs)
    ge = 0
    for _ in range(Bp):
        vals = [(-x if rng.random() < 0.5 else x) for x in diffs]
        if abs(st.median(vals)) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (Bp + 1), 4)}


def sign_test(diffs):
    pos = sum(1 for x in diffs if x > 0)
    neg = sum(1 for x in diffs if x < 0)
    n = pos + neg
    if n == 0:
        return {"n_nonzero": 0, "n_pos": 0, "n_neg": 0, "p_two_sided": None}
    p = 0.0
    for k in range(0, min(pos, neg) + 1):
        p += comb(n, k)
    p = min(1.0, 2.0 * p / (2 ** n))
    return {"n_nonzero": n, "n_pos": pos, "n_neg": neg, "p_two_sided": round(p, 4)}


def test_bundle(diffs, seed=SEED):
    return {
        "n": len(diffs),
        "median": med(diffs),
        "mean": r4(sum(diffs) / len(diffs)) if diffs else None,
        "wilcoxon": wilcoxon_signed_rank(diffs),
        "permutation": sign_flip_permutation(diffs, seed=seed),
        "permutation_median": sign_flip_permutation_median(diffs, seed=seed),
        "sign_test": sign_test(diffs),
    }


def code_share(dd, c):
    s21 = sum(dd.get(x, 0) or 0 for x in SEC)
    if s21 <= 0:
        return None
    return (dd.get(c, 0) or 0) / s21


def code_tshare(dd, c):
    tot = dd.get("TOTAL", 0) or 0
    if tot <= 0:
        return None
    return (dd.get(c, 0) or 0) / tot


# ---------------------------------------------------------------- 读入缓存
def load_dataset(fn):
    d = json.loads(fn.read_bytes().decode("utf-8"))
    ids, sizes, strides, rev = unpack_index(d)
    data = collections.defaultdict(dict)   # (geo, time) -> nace -> value
    flags = collections.defaultdict(set)   # (geo, time) -> {'b','p'}
    for k, v in d["value"].items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        if is_country(rec["geo"]):
            data[(rec["geo"], rec["time"])][rec["nace_r2"]] = float(v)
    for k, fl in (d.get("status") or {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        if is_country(rec["geo"]):
            flags[(rec["geo"], rec["time"])].add(str(fl))
    return d, data, flags


def main():
    d_ge4, data_ge4, flags_ge4 = load_dataset(CACHE_DIR / "hsw_n2_01_NR_all.json")
    d_fat, data_fat, flags_fat = load_dataset(CACHE_DIR / "hsw_n2_02_NR_all.json")
    DATA = {"D_GE4": data_ge4, "FAT": data_fat}
    FLAGS = {"D_GE4": flags_ge4, "FAT": flags_fat}

    geos = sorted({g for g, t in data_ge4} | {g for g, t in data_fat})
    years = sorted({t for g, t in data_ge4})
    assert geos and len(geos) == 31, len(geos)
    assert years == YEARS, years

    # 旗标：b 取两数据集并集；p 单独
    b_union = {k for k, v in flags_ge4.items() if "b" in v} | {k for k, v in flags_fat.items() if "b" in v}
    p_union = {k for k, v in flags_ge4.items() if "p" in v} | {k for k, v in flags_fat.items() if "p" in v}
    flag_b_by_year = dict(sorted(collections.Counter(t for g, t in b_union).items()))
    ge4_b_cy = {k for k, v in flags_ge4.items() if "b" in v}
    fat_b_cy = {k for k, v in flags_fat.items() if "b" in v}

    # ------------------------------------------------------------ 面板行
    rows = []
    for g in geos:
        for y in years:
            fb = int((g, y) in b_union)
            fp = int((g, y) in p_union)
            row = {"geo": g, "year": y, "flag_b": fb, "flag_p": fp}
            for sev, suf in (("D_GE4", "ge4"), ("FAT", "fat")):
                dd = DATA[sev].get((g, y), {})
                total = dd.get("TOTAL")
                has_total = total is not None and total > 0
                vals = {c: dd.get(c) for c in SEC}
                s21 = sum(vals[c] or 0.0 for c in SEC) if has_total else None
                unk = dd.get("UNK", 0) or 0.0
                row["total_" + suf] = total if has_total else None
                row["sum21_" + suf] = s21
                row["unk_" + suf] = unk if has_total else None
                row["unk_share_" + suf] = round(unk / total, 6) if has_total else None
                row["resid_" + suf] = round(total - s21, 6) if has_total else None
                row["cov_" + suf] = round(s21 / total, 6) if has_total else None
                row["resid_share_" + suf] = round(1.0 - s21 / total, 6) if has_total else None
                for c in SEC:
                    row["n_%s_%s" % (c.lower(), suf)] = vals[c]
                    row["share_%s_%s" % (c.lower(), suf)] = (
                        round((vals[c] or 0.0) / s21, 6) if has_total and s21 > 0 else None)
                    row["tshare_%s_%s" % (c.lower(), suf)] = (
                        round((vals[c] or 0.0) / total, 6) if has_total and total > 0 else None)
                valid = int(bool(has_total) and s21 > 0)
                row["valid_" + suf] = valid
                unk_ok = bool(has_total and row["unk_share_" + suf] <= UNK_MAX)
                if sev == "D_GE4":
                    row["main_ge4"] = int(valid and unk_ok and fb == 0)
                    row["main_ge4_b_incl"] = int(valid and unk_ok)
                    if row["main_ge4"] == 1:
                        row["excl_ge4"] = "main"
                    elif not has_total:
                        row["excl_ge4"] = "no_total"
                    elif s21 <= 0:
                        row["excl_ge4"] = "zero_sections"
                    elif not unk_ok and fb:
                        row["excl_ge4"] = "unk_gt20+flag_b"
                    elif not unk_ok:
                        row["excl_ge4"] = "unk_gt20"
                    else:
                        row["excl_ge4"] = "flag_b"
                else:
                    fat20 = bool(has_total and total >= FAT_MIN)
                    row["fat_min20"] = int(valid and fat20)
                    row["main_fat"] = int(valid and unk_ok and fb == 0 and fat20)
                    row["main_fat_b_incl"] = int(valid and unk_ok and fat20)
                    if row["main_fat"] == 1:
                        row["excl_fat"] = "main"
                    elif not has_total:
                        row["excl_fat"] = "no_total"
                    elif s21 <= 0:
                        row["excl_fat"] = "zero_sections"
                    else:
                        parts = []
                        if not unk_ok:
                            parts.append("unk_gt20")
                        if fb:
                            parts.append("flag_b")
                        if not fat20:
                            parts.append("total_lt20")
                        row["excl_fat"] = "+".join(parts) if parts else "main"
            rows.append(row)

    # ------------------------------------------------------------ 写 CSV
    meta = ["geo", "year", "flag_b", "flag_p"]
    block = []
    for suf in ("ge4", "fat"):
        block += ["total_" + suf, "sum21_" + suf, "unk_" + suf, "unk_share_" + suf,
                  "resid_" + suf, "cov_" + suf, "resid_share_" + suf]
        block += ["n_%s_%s" % (c.lower(), suf) for c in SEC]
        block += ["share_%s_%s" % (c.lower(), suf) for c in SEC]
        block += ["tshare_%s_%s" % (c.lower(), suf) for c in SEC]
        if suf == "ge4":
            block += ["valid_ge4", "main_ge4", "main_ge4_b_incl"]
        else:
            block += ["valid_fat", "fat_min20", "main_fat", "main_fat_b_incl"]
    panel_fields = meta + block
    ts1_fields = panel_fields + ["excl_ge4", "excl_fat"]

    with open(PANEL, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=panel_fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    with open(TS1, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=ts1_fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    R = {r["geo"] + "|" + r["year"]: r for r in rows}
    cys = sorted(R)

    def rsel(sev_suf, main_col, extra=None):
        out = []
        for k in cys:
            r = R[k]
            if r[main_col] != 1:
                continue
            if extra is not None:
                extra(r)
            out.append(r)
        return out

    # ------------------------------------------------------------ 样本流
    ge4_valid_r = [R[k] for k in cys if R[k]["valid_ge4"] == 1]
    fat_valid_r = [R[k] for k in cys if R[k]["valid_fat"] == 1]
    ge4_main_r = [R[k] for k in cys if R[k]["main_ge4"] == 1]
    fat_main_r = [R[k] for k in cys if R[k]["main_fat"] == 1]
    sample_flow = {
        "grid_country_years": len(rows),
        "countries": len(geos),
        "years": ["2015", "2024"],
        "ge4_total_pos": sum(1 for r in rows if r["total_ge4"] and r["total_ge4"] > 0),
        "ge4_valid": len(ge4_valid_r),
        "ge4_main": len(ge4_main_r),
        "ge4_main_countries": len({r["geo"] for r in ge4_main_r}),
        "ge4_main_2024": sum(1 for r in ge4_main_r if r["year"] == "2024"),
        "fat_total_pos": sum(1 for r in rows if r["total_fat"] and r["total_fat"] > 0),
        "fat_valid": len(fat_valid_r),
        "fat_main": len(fat_main_r),
        "fat_main_countries": len({r["geo"] for r in fat_main_r}),
        "fat_main_2024": sum(1 for r in fat_main_r if r["year"] == "2024"),
        "fat_valid_2024": sum(1 for r in fat_valid_r if r["year"] == "2024"),
        "fat_min20_2024": sum(1 for r in fat_valid_r if r["year"] == "2024" and r["total_fat"] >= FAT_MIN),
        "fat_min20_pooled": sum(1 for r in fat_valid_r if r["total_fat"] >= FAT_MIN),
        "flag_b_country_years": len(b_union),
        "flag_b_by_year": flag_b_by_year,
        "flag_p_country_years": len(p_union),
        "flag_p_list": sorted([g + "|" + t for g, t in p_union]),
        "ge4_b_country_years": len(ge4_b_cy),
        "fat_b_country_years": len(fat_b_cy),
    }

    # ------------------------------------------------------------ 完整度
    def completeness(sev, suf):
        rr = [r for r in rows if r["valid_" + suf] == 1]
        cov = [r["cov_" + suf] for r in rr]
        unk = [r["unk_share_" + suf] for r in rr]
        rs = [r["resid_share_" + suf] for r in rr]
        return {
            "n_country_years_with_TOTAL": len(rr),
            "sections_over_total_median": med(cov),
            "sections_over_total_q1": q1q3(cov)[0],
            "sections_over_total_q3": q1q3(cov)[1],
            "frac_ge_0.95": round(sum(1 for c in cov if c >= 0.95) / len(cov), 4),
            "unk_share_median": med(unk),
            "unk_share_q3": q1q3(unk)[1],
            "unk_share_max": r4(max(unk)),
            "frac_unk_le_0.20": round(sum(1 for u in unk if u <= UNK_MAX) / len(unk), 4),
            "resid_share_median": med(rs),
            "resid_share_q3": q1q3(rs)[1],
            "n_by_year": {y: sum(1 for r in rr if r["year"] == y) for y in YEARS},
        }

    completeness_out = {"D_GE4": completeness("D_GE4", "ge4"), "FAT": completeness("FAT", "fat")}

    # ------------------------------------------------------------ 分布统计工具
    def dist(vals):
        return {"n": len(vals), "median": med(vals), "q1": q1q3(vals)[0], "q3": q1q3(vals)[1],
                "min": r4(min(vals)) if vals else None, "max": r4(max(vals)) if vals else None,
                "min_geo": None, "max_geo": None}

    def comp_stats(rr, suf, with_minmax_geo=True):
        out = {}
        for c in SEC:
            vals = [r["share_%s_%s" % (c.lower(), suf)] for r in rr]
            d = dist(vals)
            if with_minmax_geo and rr:
                mn = min(rr, key=lambda r: r["share_%s_%s" % (c.lower(), suf)])
                mx = max(rr, key=lambda r: r["share_%s_%s" % (c.lower(), suf)])
                d["min_geo"] = mn["geo"]
                d["max_geo"] = mx["geo"]
            out[c] = d
        out["ranked"] = [c for c in SEC if out[c]["median"] is not None]
        out["ranked"].sort(key=lambda c: -(out[c]["median"] or 0))
        out["n_countries"] = len({r["geo"] for r in rr})
        out["n_country_years"] = len(rr)
        return out

    # y2024 三种样本：all_valid / main / fat_min20（FAT）
    y2024 = {}
    for sev, suf in (("D_GE4", "ge4"), ("FAT", "fat")):
        v24 = [r for r in rows if r["year"] == "2024" and r["valid_" + suf] == 1]
        m24 = [r for r in rows if r["year"] == "2024" and R[r["geo"] + "|2024"]["main_%s" % ("ge4" if sev == "D_GE4" else "fat")] == 1]
        y2024[sev] = {"all_valid": comp_stats(v24, suf), "main": comp_stats(m24, suf)}
        if sev == "FAT":
            f20 = [r for r in v24 if r["total_fat"] >= FAT_MIN]
            y2024[sev]["fat_min20"] = comp_stats(f20, suf)
            y2024[sev]["main_countries"] = sorted(r["geo"] for r in m24)
            y2024[sev]["fat_min20_countries"] = sorted(r["geo"] for r in f20)
            y2024[sev]["all_valid_countries"] = sorted(r["geo"] for r in v24)

    # pooled main
    pooled_main = {"D_GE4": comp_stats(ge4_main_r, "ge4"), "FAT": comp_stats(fat_main_r, "fat")}

    # bootstrap: y2024 main & pooled main，全 21 类
    bootstrap = {"D_GE4": {}, "FAT": {}}
    for sev, suf, rr in (("D_GE4", "ge4", [r for r in ge4_main_r if r["year"] == "2024"]),
                         ("FAT", "fat", [r for r in fat_main_r if r["year"] == "2024"])):
        grp = collections.defaultdict(list)
        for r in rr:
            grp[r["geo"]].append({c: r["share_%s_%s" % (c.lower(), suf)] for c in SEC})
        bootstrap[sev]["y2024"] = cluster_boot_median_groups(grp, SEC, seed=SEED)
    for sev, suf, rr in (("D_GE4", "ge4", ge4_main_r), ("FAT", "fat", fat_main_r)):
        grp = collections.defaultdict(list)
        for r in rr:
            grp[r["geo"]].append({c: r["share_%s_%s" % (c.lower(), suf)] for c in SEC})
        bootstrap[sev]["pooled"] = cluster_boot_median_groups(grp, SEC, seed=SEED)

    # ------------------------------------------------------------ 年度中位
    annual_medians = {"D_GE4": {}, "FAT": {}}
    for sev, suf in (("D_GE4", "ge4"), ("FAT", "fat")):
        for y in YEARS:
            rr = [r for r in rows if r["year"] == y and r["valid_" + suf] == 1 and r["flag_b"] == 0]
            if sev == "FAT":
                rr = [r for r in rr if r["total_fat"] >= FAT_MIN and r["unk_share_fat"] <= UNK_MAX]
            else:
                rr = [r for r in rr if r["unk_share_ge4"] <= UNK_MAX]
            d = {"n": len(rr), "n_flag_b": sum(1 for r in rows if r["year"] == y and r["flag_b"] == 1)}
            for c in SEC:
                d[c] = med([r["share_%s_%s" % (c.lower(), suf)] for r in rr])
            annual_medians[sev][y] = d

    # ------------------------------------------------------------ 配对 2015 -> 2024
    def paired_analysis(sev, suf, maincol, use_unk=True, use_fat20=True):
        cand = [g for g in geos]
        pairs = []
        for g in cand:
            r0 = R.get(g + "|2015")
            r1 = R.get(g + "|2024")
            if not r0 or not r1:
                continue
            if r0["valid_" + suf] != 1 or r1["valid_" + suf] != 1:
                continue
            if maincol:
                if r0[maincol] != 1 or r1[maincol] != 1:
                    continue
            else:
                if use_unk and (r0["unk_share_" + suf] > UNK_MAX or r1["unk_share_" + suf] > UNK_MAX):
                    continue
                if r0["flag_b"] or r1["flag_b"]:
                    continue
                if use_fat20 and sev == "FAT" and (r0["total_fat"] < FAT_MIN or r1["total_fat"] < FAT_MIN):
                    continue
            pairs.append((g, r0, r1))
        countries = [g for g, _, _ in pairs]
        out = {"n_paired": len(pairs), "countries": countries}
        percat = {c: [(r1["share_%s_%s" % (c.lower(), suf)] - r0["share_%s_%s" % (c.lower(), suf)])
                     for _, r0, r1 in pairs] for c in SEC}
        for c in SEC:
            v = percat[c]
            out[c] = {"diff_median": med(v), "q1": q1q3(v)[0], "q3": q1q3(v)[1],
                      "n_up": sum(1 for x in v if x > 0), "n_down": sum(1 for x in v if x < 0)}
        # 整群 bootstrap（每国 1 个差值）+ 检验（KEY）
        groups = {}
        for g, r0, r1 in pairs:
            groups[g] = [{c: r1["share_%s_%s" % (c.lower(), suf)] - r0["share_%s_%s" % (c.lower(), suf)]
                          for c in SEC}]
        boot = cluster_boot_median_groups(groups, KEY, seed=SEED)
        for c in KEY:
            out[c]["ci95"] = boot[c]
            out[c]["tests"] = test_bundle(percat[c], seed=SEED)
        return out

    paired_main = {
        "D_GE4": paired_analysis("D_GE4", "ge4", "main_ge4"),
        "FAT": paired_analysis("FAT", "fat", "main_fat"),
    }
    # 阶段 1 对账用（FAT 不设 ≥20 门槛、不筛 UNK：valid 两端即可）
    paired_valid_only = {
        "D_GE4": paired_analysis("D_GE4", "ge4", None, use_unk=False, use_fat20=False),
        "FAT": paired_analysis("FAT", "fat", None, use_unk=False, use_fat20=False),
    }

    # ------------------------------------------------------------ FAT - D_GE4 同国同年配对差
    def cross_sev_analysis(filter_fn, seed=SEED):
        pairs = []
        for k in cys:
            r = R[k]
            if filter_fn(r):
                pairs.append(r)
        n_pairs = len(pairs)
        percat = {}
        for c in SEC:
            v = [r["share_%s_fat" % c.lower()] - r["share_%s_ge4" % c.lower()] for r in pairs]
            percat[c] = {"diff_median": med(v), "q1": q1q3(v)[0], "q3": q1q3(v)[1],
                         "n_pos": sum(1 for x in v if x > 0), "n_neg": sum(1 for x in v if x < 0),
                         "n_zero": sum(1 for x in v if x == 0), "n": len(v)}
        # 按国家分组的聚类
        groups = collections.defaultdict(list)
        for r in pairs:
            groups[r["geo"]].append({c: r["share_%s_fat" % c.lower()] - r["share_%s_ge4" % c.lower()] for c in SEC})
        out = {"n_pairs": n_pairs, "n_countries": len(groups), "by_cat": percat,
               "countries": sorted(groups)}
        boot = cluster_boot_median_groups(groups, KEY, seed=seed)
        # 以国家均值为单元的检验（多国年时聚集）
        for c in KEY:
            cmeans = [sum(x[c] for x in groups[g]) / len(groups[g]) for g in sorted(groups)]
            out["by_cat"][c]["ci95"] = boot[c]
            out["by_cat"][c]["tests_country_mean"] = test_bundle(cmeans, seed=seed)
        # 每个国年一对的国家（2024 单年）再补配对层检验
        if all(r["year"] == "2024" for r in pairs):
            for c in KEY:
                vals = [r["share_%s_fat" % c.lower()] - r["share_%s_ge4" % c.lower()] for r in pairs]
                out["by_cat"][c]["tests_pair"] = test_bundle(vals, seed=seed)
        return out

    cross_main = {
        "pooled": cross_sev_analysis(lambda r: r["main_ge4"] == 1 and r["main_fat"] == 1),
        "y2024": cross_sev_analysis(lambda r: r["year"] == "2024" and r["main_ge4"] == 1 and r["main_fat"] == 1),
    }
    # 阶段 1 对账用：valid 双端 + FAT TOTAL≥20（不筛 UNK、不剔 b）
    cross_valid_min20 = {
        "pooled": cross_sev_analysis(lambda r: r["valid_ge4"] == 1 and r["valid_fat"] == 1 and r["total_fat"] >= FAT_MIN),
        "y2024": cross_sev_analysis(lambda r: r["year"] == "2024" and r["valid_ge4"] == 1 and r["valid_fat"] == 1 and r["total_fat"] >= FAT_MIN and r["total_ge4"] > 0),
    }

    # ------------------------------------------------------------ 敏感性
    sens = {}

    # 1) FAT 最低计数门槛（基底：valid + UNK<=20 + 非 b；FAT）
    fmt = {}
    for th in (0, 10, 20, 30, 50, 100):
        base = [r for r in fat_valid_r if r["unk_share_fat"] <= UNK_MAX and r["flag_b"] == 0 and r["total_fat"] >= th]
        b24 = [r for r in base if r["year"] == "2024"]
        fmt[str(th)] = {
            "pooled_n": len(base), "pooled_countries": len({r["geo"] for r in base}),
            "pooled": {c: med([r["share_%s_fat" % c.lower()] for r in base]) for c in FAT_TOP},
            "y2024_n": len(b24),
            "y2024": {c: med([r["share_%s_fat" % c.lower()] for r in b24]) for c in FAT_TOP},
        }
    sens["fat_min_count"] = fmt

    # 2) UNK 门槛
    ut = {}
    for th in (0.05, 0.10, 0.20, 0.30, 0.50, 1.00):
        g_base = [r for r in ge4_valid_r if r["flag_b"] == 0 and r["unk_share_ge4"] <= th]
        g24 = [r for r in g_base if r["year"] == "2024"]
        f_base = [r for r in fat_valid_r if r["flag_b"] == 0 and r["total_fat"] >= FAT_MIN and r["unk_share_fat"] <= th]
        f24 = [r for r in f_base if r["year"] == "2024"]
        ut[str(th)] = {
            "ge4_pooled_n": len(g_base), "ge4_pooled_C": med([r["share_c_ge4"] for r in g_base]),
            "ge4_2024_n": len(g24), "ge4_2024_C": med([r["share_c_ge4"] for r in g24]),
            "fat_pooled_n": len(f_base), "fat_pooled_F": med([r["share_f_fat"] for r in f_base]),
            "fat_2024_n": len(f24), "fat_2024_F": med([r["share_f_fat"] for r in f24]),
        }
    sens["unk_threshold"] = ut

    # 3) b 旗标 含/剔
    fb = {}
    g_incl = [r for r in ge4_valid_r if r["unk_share_ge4"] <= UNK_MAX]
    g_excl = [r for r in g_incl if r["flag_b"] == 0]
    f_incl = [r for r in fat_valid_r if r["unk_share_fat"] <= UNK_MAX and r["total_fat"] >= FAT_MIN]
    f_excl = [r for r in f_incl if r["flag_b"] == 0]
    fb["D_GE4"] = {
        "incl_pooled_n": len(g_incl), "incl_pooled_C": med([r["share_c_ge4"] for r in g_incl]),
        "excl_pooled_n": len(g_excl), "excl_pooled_C": med([r["share_c_ge4"] for r in g_excl]),
        "incl_2024_n": sum(1 for r in g_incl if r["year"] == "2024"),
        "incl_2024_C": med([r["share_c_ge4"] for r in g_incl if r["year"] == "2024"]),
        "excl_2024_n": sum(1 for r in g_excl if r["year"] == "2024"),
        "excl_2024_C": med([r["share_c_ge4"] for r in g_excl if r["year"] == "2024"]),
    }
    fb["FAT"] = {
        "incl_pooled_n": len(f_incl), "incl_pooled_F": med([r["share_f_fat"] for r in f_incl]),
        "excl_pooled_n": len(f_excl), "excl_pooled_F": med([r["share_f_fat"] for r in f_excl]),
        "incl_2024_n": sum(1 for r in f_incl if r["year"] == "2024"),
        "incl_2024_F": med([r["share_f_fat"] for r in f_incl if r["year"] == "2024"]),
        "excl_2024_n": sum(1 for r in f_excl if r["year"] == "2024"),
        "excl_2024_F": med([r["share_f_fat"] for r in f_excl if r["year"] == "2024"]),
    }
    sens["flag_b"] = fb

    # 4) 2020 单列（不剔 b 旗标，UNK<=20 且 FAT>=20）
    y20 = {"D_GE4": {}, "FAT": {}}
    g20 = [r for r in ge4_valid_r if r["year"] == "2020" and r["unk_share_ge4"] <= UNK_MAX]
    f20b = [r for r in fat_valid_r if r["year"] == "2020" and r["unk_share_fat"] <= UNK_MAX and r["total_fat"] >= FAT_MIN]
    y20["D_GE4"] = {"n_countries": len(g20), "n_flag_b": sum(1 for r in g20 if r["flag_b"] == 1),
                    "medians": {c: med([r["share_%s_ge4" % c.lower()] for r in g20]) for c in SEC}}
    y20["FAT"] = {"n_countries": len(f20b), "n_flag_b": sum(1 for r in f20b if r["flag_b"] == 1),
                  "medians": {c: med([r["share_%s_fat" % c.lower()] for r in f20b]) for c in SEC}}
    sens["year_2020"] = y20

    # 5) TOTAL 分母对照（2024 主样本 + 合并主样本）
    td = {"y2024": {"D_GE4": {}, "FAT": {}}, "pooled": {"D_GE4": {}, "FAT": {}}}
    for tag, rr_g, rr_f in (
        ("y2024", [r for r in ge4_main_r if r["year"] == "2024"], [r for r in fat_main_r if r["year"] == "2024"]),
        ("pooled", ge4_main_r, fat_main_r),
    ):
        for c in GE4_TOP:
            td[tag]["D_GE4"][c] = {
                "share21_median": med([r["share_%s_ge4" % c.lower()] for r in rr_g]),
                "share_total_median": med([r["tshare_%s_ge4" % c.lower()] for r in rr_g]),
                "n": len(rr_g)}
        for c in FAT_TOP:
            td[tag]["FAT"][c] = {
                "share21_median": med([r["share_%s_fat" % c.lower()] for r in rr_f]),
                "share_total_median": med([r["tshare_%s_fat" % c.lower()] for r in rr_f]),
                "n": len(rr_f)}
    sens["total_denominator"] = td

    # 6) EU27 聚合基准 2023 与 2024
    def eu27(y):
        out = {}
        for sev, suf in (("D_GE4", "ge4"), ("FAT", "fat")):
            dd = {}
            # 直接从原始缓存取 EU27_2020
            src = d_ge4 if sev == "D_GE4" else d_fat
            ids, sizes, strides, rev = unpack_index(src)
            for k, v in src["value"].items():
                pos = int(k)
                rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
                if rec["geo"] == "EU27_2020" and rec["time"] == y:
                    dd[rec["nace_r2"]] = float(v)
            tot = dd.get("TOTAL", 0.0)
            s21 = sum(dd.get(c, 0) or 0.0 for c in SEC)
            unk = dd.get("UNK", 0) or 0.0
            out[sev] = {
                "total": tot, "sections_sum": s21, "unk": unk,
                "unk_share": round(unk / tot, 4) if tot else None,
                "resid_share": round(1 - s21 / tot, 4) if tot else None,
                "share21": {c: round((dd.get(c, 0) or 0) / s21, 4) if s21 else None for c in SEC},
                "share_total": {c: round((dd.get(c, 0) or 0) / tot, 4) if tot else None for c in SEC},
                "top5": sorted(SEC, key=lambda c: -((dd.get(c, 0) or 0) / s21 if s21 else 0))[:5],
            }
        return out

    eu27_bench = {"2023": eu27("2023"), "2024": eu27("2024")}

    # 7) 2024 排除清单
    excl_2024 = {"D_GE4": [], "FAT": []}
    for r in rows:
        if r["year"] != "2024":
            continue
        if r["valid_ge4"] == 1 and r["main_ge4"] == 0:
            excl_2024["D_GE4"].append({"geo": r["geo"], "total": r["total_ge4"], "unk_share": r["unk_share_ge4"],
                                       "flag_b": r["flag_b"], "exclusion": r["excl_ge4"]})
        if r["valid_fat"] == 1 and r["main_fat"] == 0:
            excl_2024["FAT"].append({"geo": r["geo"], "total": r["total_fat"], "unk_share": r["unk_share_fat"],
                                     "flag_b": r["flag_b"], "exclusion": r["excl_fat"]})
    excl_counts_2024 = {
        "D_GE4": {"main": sum(1 for r in rows if r["year"] == "2024" and r["main_ge4"] == 1),
                  "excluded": len(excl_2024["D_GE4"])},
        "FAT": {"main": sum(1 for r in rows if r["year"] == "2024" and r["main_fat"] == 1),
                "excluded": len(excl_2024["FAT"]),
                "fat_min20": sum(1 for r in rows if r["year"] == "2024" and r["fat_min20"] == 1)},
    }

    # ------------------------------------------------------------ 对账断言（对照阶段 1）
    S1 = json.loads(STAGE1_JSON.read_bytes().decode("utf-8"))
    assertions = []

    def chk(name, cond, detail=""):
        assertions.append({"name": name, "ok": bool(cond), "detail": str(detail)})

    chk("grid_country_years=310", len(rows) == 310, len(rows))
    chk("countries=31", len(geos) == 31, len(geos))
    chk("years_2015_2024", years == YEARS, years)
    chk("ge4_total_pos=304", sample_flow["ge4_total_pos"] == 304, sample_flow["ge4_total_pos"])
    chk("fat_total_pos=304", sample_flow["fat_total_pos"] == 304, sample_flow["fat_total_pos"])
    chk("ge4_valid=304", sample_flow["ge4_valid"] == 304, sample_flow["ge4_valid"])
    chk("fat_valid=304", sample_flow["fat_valid"] == 304, sample_flow["fat_valid"])
    chk("ge4_main=268", sample_flow["ge4_main"] == 268, sample_flow["ge4_main"])
    chk("ge4_main_countries=31", sample_flow["ge4_main_countries"] == 31, sample_flow["ge4_main_countries"])
    chk("ge4_main_2024=30", sample_flow["ge4_main_2024"] == 30, sample_flow["ge4_main_2024"])
    chk("fat_main=214", sample_flow["fat_main"] == 214, sample_flow["fat_main"])
    chk("fat_main_countries=28", sample_flow["fat_main_countries"] == 28, sample_flow["fat_main_countries"])
    chk("fat_main_2024=23", sample_flow["fat_main_2024"] == 23, sample_flow["fat_main_2024"])
    chk("fat_valid_2024=30", sample_flow["fat_valid_2024"] == 30, sample_flow["fat_valid_2024"])
    chk("fat_min20_2024=24", sample_flow["fat_min20_2024"] == 24, sample_flow["fat_min20_2024"])
    chk("flag_b_union=36", sample_flow["flag_b_country_years"] == 36, sample_flow["flag_b_country_years"])
    chk("flag_b_by_year", flag_b_by_year == {"2017": 2, "2019": 1, "2020": 30, "2022": 1, "2023": 2}, flag_b_by_year)
    chk("flag_p=EL2023", p_union == {("EL", "2023")}, sorted(p_union))
    chk("flag_b_2015_2024_none", sum(1 for r in rows if r["year"] in ("2015", "2024") and r["flag_b"] == 1) == 0, "")
    chk("ge4_cov_median=0.9998", completeness_out["D_GE4"]["sections_over_total_median"] == 0.9998, completeness_out["D_GE4"]["sections_over_total_median"])
    chk("fat_cov_median=1.0", completeness_out["FAT"]["sections_over_total_median"] == 1.0, completeness_out["FAT"]["sections_over_total_median"])
    chk("ge4_frac_ge95=0.9539", completeness_out["D_GE4"]["frac_ge_0.95"] == 0.9539, completeness_out["D_GE4"]["frac_ge_0.95"])
    chk("fat_frac_ge95=0.9145", completeness_out["FAT"]["frac_ge_0.95"] == 0.9145, completeness_out["FAT"]["frac_ge_0.95"])
    chk("s1_ge4_cov_median", abs(completeness_out["D_GE4"]["sections_over_total_median"] - S1["coverage"]["D_GE4"]["sections_over_total_median"]) < 1e-9 if "sections_over_total_median" in S1["coverage"]["D_GE4"] else True, S1["coverage"]["D_GE4"].get("sections_over_total_median"))
    y24g = y2024["D_GE4"]["main"]
    for c, v in (("C", 0.2175), ("G", 0.1263), ("F", 0.1165), ("H", 0.0921), ("Q", 0.0803)):
        chk("y2024_ge4_main_%s=%.4f" % (c, v), abs(y24g[c]["median"] - v) < 5e-5, y24g[c]["median"])
    y24f = y2024["FAT"]["all_valid"]
    for c, v in (("F", 0.2425), ("H", 0.1608), ("C", 0.1511), ("A", 0.1142), ("G", 0.0745)):
        chk("y2024_fat_all_valid_%s=%.4f" % (c, v), abs(y24f[c]["median"] - v) < 5e-5, y24f[c]["median"])
    y24f20 = y2024["FAT"]["fat_min20"]
    for c, v in (("F", 0.2308), ("H", 0.1608), ("C", 0.1511), ("A", 0.1142), ("G", 0.0761)):
        chk("y2024_fat_min20_%s=%.4f" % (c, v), abs(y24f20[c]["median"] - v) < 5e-5, y24f20[c]["median"])
    # paired 2015->2024 对账（valid only 与阶段 1 一致）
    pv_g = paired_valid_only["D_GE4"]
    chk("paired_ge4_valid_n=30", pv_g["n_paired"] == 30, pv_g["n_paired"])
    chk("paired_ge4_C=-0.0180", abs(pv_g["C"]["diff_median"] + 0.0180) < 5e-5 and pv_g["C"]["n_up"] == 4 and pv_g["C"]["n_down"] == 26,
        (pv_g["C"]["diff_median"], pv_g["C"]["n_up"], pv_g["C"]["n_down"]))
    chk("paired_ge4_Q=+0.0163", abs(pv_g["Q"]["diff_median"] - 0.0163) < 5e-5 and pv_g["Q"]["n_up"] == 24 and pv_g["Q"]["n_down"] == 6,
        (pv_g["Q"]["diff_median"], pv_g["Q"]["n_up"], pv_g["Q"]["n_down"]))
    pv_f = paired_valid_only["FAT"]
    chk("paired_fat_valid_n=30", pv_f["n_paired"] == 30, pv_f["n_paired"])
    chk("paired_fat_C=-0.0377", abs(pv_f["C"]["diff_median"] + 0.0377) < 5e-5, pv_f["C"]["diff_median"])
    chk("paired_fat_F=+0.0261", abs(pv_f["F"]["diff_median"] - 0.0261) < 5e-5, pv_f["F"]["diff_median"])
    chk("paired_fat_A=+0.0160", abs(pv_f["A"]["diff_median"] - 0.0160) < 5e-5, pv_f["A"]["diff_median"])
    # 配对主样本
    pm_g = paired_main["D_GE4"]
    chk("paired_main_ge4_n=30", pm_g["n_paired"] == 30, pm_g["n_paired"])
    pm_f = paired_main["FAT"]
    chk("paired_main_fat_n=23", pm_f["n_paired"] == 23, pm_f["n_paired"])
    # FAT - D_GE4 24/247 对账（valid + FAT total>=20）
    c24 = cross_valid_min20["y2024"]["by_cat"]
    chk("cross_valid24_n=24", cross_valid_min20["y2024"]["n_pairs"] == 24, cross_valid_min20["y2024"]["n_pairs"])
    for c, medv, pos in (("F", 0.1110, 20), ("A", 0.0805, 22), ("H", 0.0654, 21), ("C", -0.0939, 5), ("Q", -0.0698, 1)):
        chk("cross24_%s=%.4f_pos%d" % (c, medv, pos),
            abs(c24[c]["diff_median"] - medv) < 5e-5 and c24[c]["n_pos"] == pos,
            (c24[c]["diff_median"], c24[c]["n_pos"]))
    cp = cross_valid_min20["pooled"]
    chk("cross_pooled_valid_n=247_c28", cp["n_pairs"] == 247 and cp["n_countries"] == 28, (cp["n_pairs"], cp["n_countries"]))
    for c, medv, pos in (("A", 0.0833, 227), ("F", 0.1097, 222), ("H", 0.0738, 227), ("G", -0.0496, 25), ("C", -0.0794, 54), ("Q", -0.0703, 3)):
        chk("cross_pooled_%s=%.4f_pos%d" % (c, medv, pos),
            abs(cp["by_cat"][c]["diff_median"] - medv) < 5e-5 and cp["by_cat"][c]["n_pos"] == pos,
            (cp["by_cat"][c]["diff_median"], cp["by_cat"][c]["n_pos"]))
    # 计数与 UNK
    f24_valid = [r for r in rows if r["year"] == "2024" and r["valid_fat"] == 1]
    totals = sorted(r["total_fat"] for r in f24_valid)
    chk("fat_2024_total_median=40_min=4", totals[len(totals) // 2] == 40 and min(totals) == 4, (med(totals), min(totals)))
    chk("fat_2024_lt20=6", sum(1 for x in totals if x < 20) == 6, sum(1 for x in totals if x < 20))
    dk = R["DK|2024"]
    chk("DK_2024_fat_unk=0.3125", abs(dk["unk_share_fat"] - 0.3125) < 1e-6 and dk["unk_fat"] == 10, dk["unk_share_fat"])
    unkhi = sorted([r["geo"] + "|" + r["year"] for r in fat_valid_r if r["unk_share_fat"] > UNK_MAX])
    chk("fat_unk_gt20_list", unkhi == ["CZ|2018", "DK|2024", "NO|2022"], unkhi)
    # 一致性不变量：main 必然 valid 且 flag_b=0 且 unk<=20
    inv = all((r["main_ge4"] == 1) <= (r["valid_ge4"] == 1 and r["flag_b"] == 0 and r["unk_share_ge4"] <= UNK_MAX) for r in rows)
    inv = inv and all((r["main_fat"] == 1) <= (r["valid_fat"] == 1 and r["flag_b"] == 0 and r["unk_share_fat"] <= UNK_MAX and r["total_fat"] >= FAT_MIN) for r in rows)
    chk("main_invariants", inv, "")
    # 份额合计
    ssum = max(abs(sum(r["share_%s_ge4" % c.lower()] for c in SEC) - 1) for r in ge4_valid_r)
    chk("share21_sums_to_1", ssum < 1e-4, round(ssum, 8))
    # CSV 读回
    with open(PANEL, newline="", encoding="utf-8") as f:
        pr = list(csv.DictReader(f))
    with open(TS1, newline="", encoding="utf-8") as f:
        tr = list(csv.DictReader(f))
    chk("panel_csv_310_rows", len(pr) == 310, len(pr))
    chk("table_s1_310_rows", len(tr) == 310, len(tr))
    chk("table_s1_has_excl", all(k in tr[0] for k in ("excl_ge4", "excl_fat")), "")

    # 阶段 1 JSON 中对照数值（仅在键存在时检查）
    s1_checks = []
    for sev, key in (("D_GE4", "y_last_ge4_min50"), ("FAT", "y_last_fat_min20")):
        if key in S1:
            ranked = S1[key]["ranked"]
            s1_checks.append({"sev": sev, "key": key, "n_countries": S1[key]["n_countries"], "ranked_top5": ranked[:5]})
            chk("stage1_%s_ranked_top5_match" % key,
                ranked[:5] == y2024["D_GE4"]["all_valid"]["ranked"][:5] if sev == "D_GE4" else ranked[:5] == y2024["FAT"]["fat_min20"]["ranked"][:5],
                (ranked[:5], y2024["D_GE4"]["all_valid"]["ranked"][:5] if sev == "D_GE4" else y2024["FAT"]["fat_min20"]["ranked"][:5]))

    results = {
        "generated": "2026-12-24",
        "dataset": "hsw_n2_01 (D_GE4, NACE Rev.2, sex=T, NR) & hsw_n2_02 (FAT, NACE Rev.2, NR), Eurostat ESAW",
        "doi": {"hsw_n2_01": "10.2908/HSW_N2_01", "hsw_n2_02": "10.2908/HSW_N2_02"},
        "seed": SEED,
        "bootstrap_B": B,
        "permutation_B": B_PERM,
        "categories": SEC,
        "category_labels": SEC_LABELS,
        "key_categories": KEY,
        "unk_max": UNK_MAX,
        "fat_min": FAT_MIN,
        "sample_flow": sample_flow,
        "completeness": completeness_out,
        "y2024": y2024,
        "pooled_main": pooled_main,
        "annual_medians": annual_medians,
        "bootstrap": bootstrap,
        "paired_2015_2024": paired_main,
        "paired_2015_2024_valid_only": paired_valid_only,
        "fat_minus_ge4": cross_main,
        "fat_minus_ge4_valid_fat_min20": cross_valid_min20,
        "sensitivity": sens,
        "eu27_benchmark": eu27_bench,
        "excluded_2024": excl_2024,
        "excluded_counts_2024": excl_counts_2024,
        "stage1_ranked_checks": s1_checks,
        "assertions": assertions,
        "assertions_all_ok": all(a["ok"] for a in assertions),
    }
    OUT.write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")

    bad = [a for a in assertions if not a["ok"]]
    print("ASSERTIONS: %d total, %d failed" % (len(assertions), len(bad)))
    for a in bad:
        print("  FAIL:", a["name"], a["detail"])
    print("sample_flow:", json.dumps(sample_flow, ensure_ascii=False))
    print("ge4_main_2024 median top5:", [(c, y24g[c]["median"]) for c in y24g["ranked"][:6]])
    print("fat_min20_2024 median top5:", [(c, y24f20[c]["median"]) for c in y24f20["ranked"][:6]])
    print("fat_main_2024 median top5:", [(c, y2024["FAT"]["main"][c]["median"]) for c in y2024["FAT"]["main"]["ranked"][:6]])
    print("paired main D_GE4 n=%d FAT n=%d" % (pm_g["n_paired"], pm_f["n_paired"]))
    for c in KEY:
        print("  paired G %s med=%s CI=%s p(W)=%s" % (c, pm_g[c]["diff_median"], pm_g[c].get("ci95"), pm_g[c]["tests"]["wilcoxon"]["p_two_sided"]))
    for c in KEY:
        print("  paired F %s med=%s CI=%s p(W)=%s" % (c, pm_f[c]["diff_median"], pm_f[c].get("ci95"), pm_f[c]["tests"]["wilcoxon"]["p_two_sided"]))
    cm = cross_main["y2024"]
    print("cross main 2024 n=%d countries=%d" % (cm["n_pairs"], cm["n_countries"]))
    for c in KEY:
        print("  cross24 %s med=%s pos=%s/%s p(W)=%s" % (c, cm["by_cat"][c]["diff_median"], cm["by_cat"][c]["n_pos"], cm["by_cat"][c]["n"], cm["by_cat"][c].get("tests_pair", {}).get("wilcoxon", {}).get("p_two_sided")))
    cp_m = cross_main["pooled"]
    print("cross main pooled n=%d countries=%d" % (cp_m["n_pairs"], cp_m["n_countries"]))
    for c in KEY:
        print("  crossP %s med=%s pos=%s/%s p(W countrymean)=%s" % (c, cp_m["by_cat"][c]["diff_median"], cp_m["by_cat"][c]["n_pos"], cp_m["by_cat"][c]["n"], cp_m["by_cat"][c].get("tests_country_mean", {}).get("wilcoxon", {}).get("p_two_sided")))
    return 0 if not bad else 1


if __name__ == "__main__":
    raise SystemExit(main())
