# -*- coding: utf-8 -*-
"""round-009 候选 1 · 阶段 2 v0.2 就业分母基准分析（回应 Gate B P0.3）。

只读：industry_panel.csv（主样本标记与 21 类计数/份额）
      _cache_emp/lfsa_egan2_THS_PER_T_Y20-64_2015-2024.json（Eurostat LFS 行业就业，离线缓存）
输出：results_employment_denominator.json、employment_panel.csv、就业分母基准分析_v02.md
不联网，不改阶段 2 原结果与稿件。
"""
import csv
import json
import math
import statistics as st
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PANEL = HERE / "industry_panel.csv"
CACHE = HERE / "_cache_emp" / "lfsa_egan2_THS_PER_T_Y20-64_2015-2024.json"
OUT_JSON = HERE / "results_employment_denominator.json"
OUT_CSV = HERE / "employment_panel.csv"
OUT_MD = HERE / "就业分母基准分析_v02.md"

SECTIONS = list("ABCDEFGHIJKLMNOPQRSTU")
KEY = ["A", "C", "F", "G", "H", "Q"]
LABELS = {
    "A": "农林渔", "B": "采矿", "C": "制造业", "D": "电力燃气", "E": "供水与废物",
    "F": "建筑", "G": "批发零售", "H": "运输仓储", "I": "住宿餐饮", "J": "信息通信",
    "K": "金融保险", "L": "房地产", "M": "专业技术", "N": "行政支持", "O": "公共管理",
    "P": "教育", "Q": "卫生社会", "R": "文体娱乐", "S": "其他服务", "T": "家庭雇主",
    "U": "国际组织",
}
SEED = 20261223
B = 2000


def unpack(d):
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
    out = {}
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
        out[(rec["geo"], rec["time"], rec["nace_r2"])] = float(v)
    return out


def sign_test_p(n_pos, n_neg):
    n = n_pos + n_neg
    if n == 0:
        return 1.0
    k = min(n_pos, n_neg)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / (2 ** n)
    return round(min(1.0, 2 * tail), 4)


def boot_cluster(recs, vals_fn, seed, B=B):
    """按国家整群有放回重抽，返回统计量（中位数）的 95% 百分位区间。"""
    by = {}
    for x in recs:
        by.setdefault(x["geo"], []).append(x)
    geos = sorted(by)
    arrs = [np.asarray(vals_fn(by[g]), dtype=float) for g in geos]
    arrs = [a for a in arrs if a.size > 0]
    if not arrs:
        return None
    rng = np.random.default_rng(seed)
    n = len(arrs)
    out = np.empty(B)
    for b in range(B):
        idx = rng.integers(0, n, n)
        out[b] = np.median(np.concatenate([arrs[i] for i in idx]))
    return [round(float(np.percentile(out, 2.5)), 4), round(float(np.percentile(out, 97.5)), 4)]


def q1q3(vals):
    if not vals:
        return None, None
    a = np.asarray(vals, dtype=float)
    return round(float(np.percentile(a, 25)), 4), round(float(np.percentile(a, 75)), 4)


def main():
    rows = list(csv.DictReader(PANEL.open(encoding="utf-8-sig")))
    d = json.loads(CACHE.read_text(encoding="utf-8"))
    emp = unpack(d)

    recs = {"D_GE4": [], "FAT": []}
    panel_out = []
    coverage = {"D_GE4": {"main": 0, "with_emp": 0, "by_year": {}},
                "FAT": {"main": 0, "with_emp": 0, "by_year": {}}}
    min_avail = 99

    for r in rows:
        geo, year = r["geo"], r["year"]
        e_sec = {}
        for c in SECTIONS:
            v = emp.get((geo, year, c))
            e_sec[c] = float(v) if v is not None else None
        e_total = emp.get((geo, year, "TOTAL"))
        avail = sum(1 for c in SECTIONS if (e_sec[c] is not None and e_sec[c] > 0))
        emp_sum = sum(v for v in e_sec.values() if v is not None)
        emp_ok = (e_total is not None and e_total > 0 and emp_sum > 0)

        rowcsv = {
            "geo": geo, "year": year,
            "emp_total_ths": round(float(e_total), 1) if e_total is not None else "",
            "emp_sum21_ths": round(emp_sum, 1) if emp_sum > 0 else "",
            "emp_avail_sections": avail if emp_ok else 0,
        }
        for c in SECTIONS:
            rowcsv["emp_share_" + c.lower()] = (
                round(e_sec[c] / emp_sum, 6) if (emp_ok and e_sec[c] is not None) else "")
        for suf in ("ge4", "fat"):
            for c in SECTIONS:
                v = r.get("n_%s_%s" % (c.lower(), suf), "")
                if emp_ok and (e_sec[c] or 0) > 0 and v not in ("", None):
                    rowcsv["rate_%s_%s" % (suf, c.lower())] = round(100.0 * float(v) / e_sec[c], 2)
                else:
                    rowcsv["rate_%s_%s" % (suf, c.lower())] = ""
        panel_out.append(rowcsv)

        for sev, suf, flag in (("D_GE4", "ge4", "main_ge4"), ("FAT", "fat", "main_fat")):
            if r[flag] != "1":
                continue
            coverage[sev]["main"] += 1
            if not emp_ok:
                continue
            coverage[sev]["with_emp"] += 1
            coverage[sev]["by_year"][year] = coverage[sev]["by_year"].get(year, 0) + 1
            min_avail = min(min_avail, avail)

            n = {c: float(r["n_%s_%s" % (c.lower(), suf)]) for c in SECTIONS}
            s = {c: float(r["share_%s_%s" % (c.lower(), suf)]) for c in SECTIONS}
            e = {c: ((e_sec[c] if e_sec[c] is not None else 0.0) / emp_sum) for c in SECTIONS}
            delta = {c: s[c] - e[c] for c in SECTIONS}
            R = {c: (s[c] / e[c] if e[c] > 0 else None) for c in SECTIONS}
            rate = {c: (100.0 * n[c] / e_sec[c] if (e_sec[c] or 0) > 0 else None) for c in SECTIONS}
            D = 0.5 * sum(abs(delta[c]) for c in SECTIONS)
            recs[sev].append({
                "geo": geo, "year": year, "flag_b": r["flag_b"],
                "n": n, "s": s, "e": e, "delta": delta, "R": R, "rate": rate,
                "emp": {c: (e_sec[c] if (e_sec[c] is not None and e_sec[c] > 0) else 0.0) for c in SECTIONS},
                "D": D,
                "overall_rate_100k": 100.0 * sum(n.values()) / emp_sum,
                "overall_rate_total": 100.0 * sum(n.values()) / float(e_total),
                "emp_ratio_s21_total": emp_sum / float(e_total),
                "sum21_check": float(r["sum21_%s" % suf]),
            })

    assertions = []

    def check(name, ok, detail=""):
        assertions.append({"name": name, "ok": bool(ok), "detail": str(detail)})
        if not ok:
            print("FAIL:", name, detail)

    # ---------- 汇总函数 ----------
    def cat_stats(rcs, cat, ci=False, seed=SEED):
        with_e = [x for x in rcs if x["e"][cat] > 0]
        s_all = [x["s"][cat] for x in rcs]
        e_vals = [x["e"][cat] for x in with_e]
        d_vals = [x["delta"][cat] for x in with_e]
        r_vals = [x["R"][cat] for x in with_e if x["R"][cat] is not None]
        rate_vals = [x["rate"][cat] for x in with_e if x["rate"][cat] is not None]
        out = {
            "n": len(rcs), "n_emp_pos": len(with_e),
            "median_s": round(st.median(s_all), 4),
            "median_e": round(st.median(e_vals), 4) if e_vals else None,
            "median_delta": round(st.median(d_vals), 4) if d_vals else None,
            "median_R": round(st.median(r_vals), 3) if r_vals else None,
            "median_rate_100k": round(st.median(rate_vals), 2) if rate_vals else None,
        }
        q1, q3 = q1q3(d_vals)
        out["q1_delta"], out["q3_delta"] = q1, q3
        q1, q3 = q1q3(r_vals)
        out["q1_R"], out["q3_R"] = q1, q3
        if with_e:
            num = sum(x["n"][cat] for x in with_e)
            den = sum(x["emp"][cat] for x in with_e)
            out["pooled_rate_100k"] = round(100.0 * num / den, 2)
            tot_n = sum(sum(x["n"].values()) for x in with_e)
            tot_e = sum(sum(x["emp"].values()) for x in with_e)
            out["pooled_share_ratio"] = round((num / tot_n) / (den / tot_e), 3)
        if ci:
            out["ci95_delta"] = boot_cluster(
                rcs, lambda rs, cat=cat: [x["delta"][cat] for x in rs if x["e"][cat] > 0], seed)
            out["ci95_R"] = boot_cluster(
                rcs, lambda rs, cat=cat: [x["R"][cat] for x in rs if x["e"][cat] > 0 and x["R"][cat] is not None], seed + 17)
        return out

    def D_stats(rcs, ci=False, seed=SEED):
        vals = [x["D"] for x in rcs]
        q1, q3 = q1q3(vals)
        out = {"n": len(rcs), "median": round(st.median(vals), 4), "q1": q1, "q3": q3,
               "min": round(min(vals), 4), "max": round(max(vals), 4)}
        if ci:
            out["ci95_median"] = boot_cluster(rcs, lambda rs: [x["D"] for x in rs], seed)
        return out

    out = {
        "generated": time.strftime("%Y-%m-%d %H:%M"),
        "dataset": {
            "employment": {"code": "lfsa_egan2", "label": d.get("label"), "updated": d.get("updated"),
                           "query": {"unit": "THS_PER", "sex": "T", "age": "Y20-64", "years": "2015-2024", "geos": 31}},
            "injuries": {"hsw_n2_01": "D_GE4", "hsw_n2_02": "FAT"},
        },
        "seed": SEED, "bootstrap_B": B,
        "definitions": {
            "employment_share": "emp_c / sum21(emp)",
            "excess_share_pp": "injury share s_c - employment share e_c",
            "representation_ratio": "R_c = s_c / e_c, equals industry rate divided by all-industry rate",
            "rate_per_100k": "100 * n_c / emp_c (emp in thousands)",
            "dissimilarity_index": "D = 0.5 * sum21 |s_c - e_c|",
        },
        "coverage": {
            "D_GE4": {"main_country_years": coverage["D_GE4"]["main"], "with_emp": coverage["D_GE4"]["with_emp"],
                      "by_year": coverage["D_GE4"]["by_year"]},
            "FAT": {"main_country_years": coverage["FAT"]["main"], "with_emp": coverage["FAT"]["with_emp"],
                    "by_year": coverage["FAT"]["by_year"]},
            "min_avail_sections_in_main": min_avail,
        },
    }

    # ---------- 2024 与合并主样本 ----------
    out["y2024"] = {}
    out["pooled_main"] = {}
    for sev in ("D_GE4", "FAT"):
        r24 = [x for x in recs[sev] if x["year"] == "2024"]
        pooled = recs[sev]
        out["y2024"][sev] = {
            "n": len(r24), "n_countries": len({x["geo"] for x in r24}),
            "categories": {c: cat_stats(r24, c, ci=(c in KEY), seed=SEED + 100 + i * 31)
                           for i, c in enumerate(SECTIONS)},
            "dissimilarity": D_stats(r24, ci=True, seed=SEED + 700),
            "overall_rate_100k_median": round(st.median([x["overall_rate_100k"] for x in r24]), 1),
            "overall_rate_total_median": round(st.median([x["overall_rate_total"] for x in r24]), 1),
            "emp_ratio_median": round(st.median([x["emp_ratio_s21_total"] for x in r24]), 4),
        }
        out["pooled_main"][sev] = {
            "n_country_years": len(pooled), "n_countries": len({x["geo"] for x in pooled}),
            "categories": {c: cat_stats(pooled, c, ci=(c in KEY), seed=SEED + 200 + i * 31)
                           for i, c in enumerate(SECTIONS)},
            "dissimilarity": D_stats(pooled, ci=True, seed=SEED + 800),
            "overall_rate_100k_median": round(st.median([x["overall_rate_100k"] for x in pooled]), 1),
        }

    # ---------- 2024 同国 FAT 减 D_GE4（就业份额相同，差值等于事故份额差） ----------
    m_g = {x["geo"]: x for x in recs["D_GE4"] if x["year"] == "2024"}
    m_f = {x["geo"]: x for x in recs["FAT"] if x["year"] == "2024"}
    pairs24 = sorted(set(m_g) & set(m_f))

    def pair_stats_24(cat, seed=SEED):
        diff = [m_f[g]["s"][cat] - m_g[g]["s"][cat] for g in pairs24]
        ratio = []
        for g in pairs24:
            rg, rf = m_g[g]["R"][cat], m_f[g]["R"][cat]
            if rg not in (None, 0) and rf is not None:
                ratio.append(rf / rg)
        q1, q3 = q1q3(diff)
        q1r, q3r = q1q3(ratio)
        n_pos = sum(1 for v in diff if v > 0)
        n_neg = sum(1 for v in diff if v < 0)
        out = {
            "n_pairs": len(pairs24), "median_diff": round(st.median(diff), 4),
            "q1_diff": q1, "q3_diff": q3, "n_pos": n_pos, "n_neg": n_neg,
            "sign_test_p": sign_test_p(n_pos, n_neg),
            "median_delta_fat": round(st.median([m_f[g]["delta"][cat] for g in pairs24]), 4),
            "median_delta_ge4": round(st.median([m_g[g]["delta"][cat] for g in pairs24]), 4),
            "median_ratio_fat_over_ge4": round(st.median(ratio), 3) if ratio else None,
            "q1_ratio": q1r, "q3_ratio": q3r,
        }
        return out

    out["paired_fat_minus_ge4_2024"] = {
        "n_pairs": len(pairs24), "countries": pairs24,
        "categories": {c: pair_stats_24(c) for c in SECTIONS},
        "dissimilarity_diff": {
            "median_D_fat": round(st.median([m_f[g]["D"] for g in pairs24]), 4),
            "median_D_ge4": round(st.median([m_g[g]["D"] for g in pairs24]), 4),
            "median_diff": round(st.median([m_f[g]["D"] - m_g[g]["D"] for g in pairs24]), 4),
        },
    }

    # ---------- 2015 → 2024 同国配对变化（事故份额、就业份额、超额、代表比、发生率） ----------
    out["paired_2015_2024"] = {}
    for sev in ("D_GE4", "FAT"):
        a15 = {x["geo"]: x for x in recs[sev] if x["year"] == "2015"}
        a24 = {x["geo"]: x for x in recs[sev] if x["year"] == "2024"}
        pp = sorted(set(a15) & set(a24))
        cats = {}
        for i, c in enumerate(SECTIONS):
            ds = [a24[g]["s"][c] - a15[g]["s"][c] for g in pp]
            de = [a24[g]["e"][c] - a15[g]["e"][c] for g in pp]
            dd = [a24[g]["delta"][c] - a15[g]["delta"][c] for g in pp]
            drate = [a24[g]["rate"][c] - a15[g]["rate"][c] for g in pp
                     if a24[g]["rate"][c] is not None and a15[g]["rate"][c] is not None]
            dr = [a24[g]["R"][c] - a15[g]["R"][c] for g in pp
                  if a24[g]["R"][c] is not None and a15[g]["R"][c] is not None]
            n_up = sum(1 for v in ds if v > 0)
            n_down = sum(1 for v in ds if v < 0)
            item = {
                "n_pairs": len(pp),
                "ds_median": round(st.median(ds), 4), "ds_up": n_up, "ds_down": n_down,
                "de_median": round(st.median(de), 4),
                "de_up": sum(1 for v in de if v > 0), "de_down": sum(1 for v in de if v < 0),
                "ddelta_median": round(st.median(dd), 4),
                "ddelta_up": sum(1 for v in dd if v > 0), "ddelta_down": sum(1 for v in dd if v < 0),
                "ddelta_sign_test_p": sign_test_p(sum(1 for v in dd if v > 0), sum(1 for v in dd if v < 0)),
                "drate_median": round(st.median(drate), 2) if drate else None,
                "dR_median": round(st.median(dr), 3) if dr else None,
                "dR_up": sum(1 for v in dr if v > 0), "dR_down": sum(1 for v in dr if v < 0),
            }
            if c in KEY:
                ds_seed = SEED + 300 + i * 37
                item["ci95_ds"] = boot_cluster(
                    [{"geo": g, "v": a24[g]["s"][c] - a15[g]["s"][c]} for g in pp],
                    lambda rs: [x["v"] for x in rs], ds_seed)
                item["ci95_delta_delta"] = boot_cluster(
                    [{"geo": g, "v": a24[g]["delta"][c] - a15[g]["delta"][c]} for g in pp],
                    lambda rs: [x["v"] for x in rs], ds_seed + 5)
                item["ci95_dR"] = boot_cluster(
                    [{"geo": g, "v": a24[g]["R"][c] - a15[g]["R"][c]} for g in pp
                     if a24[g]["R"][c] is not None and a15[g]["R"][c] is not None],
                    lambda rs: [x["v"] for x in rs], ds_seed + 9)
            cats[c] = item
        out["paired_2015_2024"][sev] = {"n_pairs": len(pp), "countries": pp, "categories": cats}

    # ---------- 断言 ----------
    check("main.D_GE4==268", coverage["D_GE4"]["main"] == 268, coverage["D_GE4"]["main"])
    check("main.FAT==214", coverage["FAT"]["main"] == 214, coverage["FAT"]["main"])
    check("main_with_emp.D_GE4==268", coverage["D_GE4"]["with_emp"] == 268, coverage["D_GE4"]["with_emp"])
    check("main_with_emp.FAT==214", coverage["FAT"]["with_emp"] == 214, coverage["FAT"]["with_emp"])
    check("2024.D_GE4==30", out["y2024"]["D_GE4"]["n"] == 30, out["y2024"]["D_GE4"]["n"])
    check("2024.FAT==23", out["y2024"]["FAT"]["n"] == 23, out["y2024"]["FAT"]["n"])
    check("min_avail_sections>=15", min_avail >= 15, min_avail)

    for sev in ("D_GE4", "FAT"):
        for x in recs[sev]:
            key = "%s.%s.%s" % (sev, x["geo"], x["year"])
            check("share_sum." + key, abs(sum(x["s"].values()) - 1.0) < 1e-4, sum(x["s"].values()))
            check("emp_sum." + key, abs(sum(x["e"].values()) - 1.0) < 1e-9, sum(x["e"].values()))
            check("n_sum." + key, abs(sum(x["n"].values()) - x["sum21_check"]) < 1.0, (sum(x["n"].values()), x["sum21_check"]))
            for c in SECTIONS:
                if abs(x["delta"][c] - (x["s"][c] - x["e"][c])) > 1e-12:
                    check("delta_id." + key + "." + c, False)
                if x["e"][c] > 0:
                    if abs(x["R"][c] * x["e"][c] - x["s"][c]) > 1e-6:
                        check("R_id." + key + "." + c, False)
                    if x["rate"][c] is not None and abs(x["rate"][c] * x["emp"][c] - 100.0 * x["n"][c]) > 1e-5:
                        check("rate_id." + key + "." + c, False)
            if not (0 <= x["D"] <= 1):
                check("D_range." + key, False, x["D"])

    check("y2024.D_GE4.C==0.2175", abs(out["y2024"]["D_GE4"]["categories"]["C"]["median_s"] - 0.2175) < 1e-9,
          out["y2024"]["D_GE4"]["categories"]["C"]["median_s"])
    check("y2024.FAT.F==0.2256", abs(out["y2024"]["FAT"]["categories"]["F"]["median_s"] - 0.2256) < 1e-9,
          out["y2024"]["FAT"]["categories"]["F"]["median_s"])
    p24 = out["paired_fat_minus_ge4_2024"]
    check("pair24.n==23", p24["n_pairs"] == 23, p24["n_pairs"])
    check("pair24.F==0.1029", abs(p24["categories"]["F"]["median_diff"] - 0.1029) < 1e-9,
          p24["categories"]["F"]["median_diff"])
    check("pair24.C==-0.0960", abs(p24["categories"]["C"]["median_diff"] + 0.096) < 1e-9,
          p24["categories"]["C"]["median_diff"])
    check("pair24.H==0.0642", abs(p24["categories"]["H"]["median_diff"] - 0.0642) < 1e-9,
          p24["categories"]["H"]["median_diff"])
    check("pair24.G==-0.0545", abs(p24["categories"]["G"]["median_diff"] + 0.0545) < 1e-9,
          p24["categories"]["G"]["median_diff"])
    check("pair24.Q==-0.0694", abs(p24["categories"]["Q"]["median_diff"] + 0.0694) < 1e-9,
          p24["categories"]["Q"]["median_diff"])
    check("pair24.A==0.0756", abs(p24["categories"]["A"]["median_diff"] - 0.0756) < 1e-9,
          p24["categories"]["A"]["median_diff"])
    # 同国同年共用就业份额，逐国 delta 之差必须等于事故份额差（中位数之差不等同）
    for c in KEY:
        gap_vals = [m_f[g]["delta"][c] - m_g[g]["delta"][c] for g in pairs24]
        diff_vals = [m_f[g]["s"][c] - m_g[g]["s"][c] for g in pairs24]
        check("pair24.delta_gap_equals_share_diff.%s" % c,
              all(abs(a - b) < 1e-12 for a, b in zip(gap_vals, diff_vals)) and
              abs(round(st.median(gap_vals), 4) - p24["categories"][c]["median_diff"]) < 1e-9,
              (round(st.median(gap_vals), 4), p24["categories"][c]["median_diff"]))
    pr = out["paired_2015_2024"]
    check("pair15_24.D_GE4.n==30", pr["D_GE4"]["n_pairs"] == 30, pr["D_GE4"]["n_pairs"])
    check("pair15_24.FAT.n==23", pr["FAT"]["n_pairs"] == 23, pr["FAT"]["n_pairs"])
    check("pair15_24.D_GE4.C.ds==-0.0180", abs(pr["D_GE4"]["categories"]["C"]["ds_median"] + 0.018) < 1e-9,
          pr["D_GE4"]["categories"]["C"]["ds_median"])
    check("pair15_24.FAT.C.ds==-0.0330", abs(pr["FAT"]["categories"]["C"]["ds_median"] + 0.033) < 1e-9,
          pr["FAT"]["categories"]["C"]["ds_median"])
    check("emp_ratio.2024.D_GE4==0.998",
          abs(out["y2024"]["D_GE4"]["emp_ratio_median"] - 0.998) < 0.005, out["y2024"]["D_GE4"]["emp_ratio_median"])
    orr = out["y2024"]["D_GE4"]["overall_rate_100k_median"]
    check("overall_rate.D_GE4.2024.range", 100 <= orr <= 5000, orr)
    orf = out["y2024"]["FAT"]["overall_rate_100k_median"]
    check("overall_rate.FAT.2024.range", 0.5 <= orf <= 50, orf)
    check("pair24.D_fat>D_ge4", p24["dissimilarity_diff"]["median_diff"] > 0, p24["dissimilarity_diff"]["median_diff"])

    out["assertions"] = assertions
    out["assertions_all_ok"] = all(a["ok"] for a in assertions)
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    # ---------- employment_panel.csv ----------
    hdr = ["geo", "year", "emp_total_ths", "emp_sum21_ths", "emp_avail_sections"]
    hdr += ["emp_share_" + c.lower() for c in SECTIONS]
    hdr += ["rate_ge4_" + c.lower() for c in SECTIONS]
    hdr += ["rate_fat_" + c.lower() for c in SECTIONS]
    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=hdr)
        w.writeheader()
        for row in panel_out:
            w.writerow({k: row.get(k, "") for k in hdr})

    # ---------- md 报告 ----------
    n_assert = len(assertions)
    n_fail = sum(1 for a in assertions if not a["ok"])

    def pct(x):
        return "%.2f" % (x * 100)

    def ci_pct(c):
        return "%.2f 到 %.2f" % (c[0] * 100, c[1] * 100) if c else "无"

    L = []
    L.append("# 就业分母基准分析（lfsa_egan2，v0.2 增补）")
    L.append("")
    L.append("> 2026-12-24 ｜ round-009 候选 1（Eurostat ESAW 行业构成与严重度梯度）｜ 回应 Gate B P0.3 ｜ 脚本 `analyze_employment_denominator.py` ｜ 结果 `results_employment_denominator.json`")
    L.append("")
    L.append("## 1. 目的")
    L.append("")
    L.append("Gate B 指出 v0.1 只报事故的行业构成，缺就业或行业发生率分母基准，无法区分伤害构成与劳动力构成。本增补引入 Eurostat 劳动力调查按 NACE 一级大类的就业人数（lfsa_egan2），计算分行业就业份额、每 10 万就业人员事故率与代表性比，把事故行业构成与就业结构正面对照，作为 v0.2 的创新性补强与最笨合理基准。")
    L.append("")
    L.append("## 2. 数据与口径")
    L.append("")
    L.append("- 就业：Eurostat lfsa_egan2（%s），unit=THS_PER（千人），sex=T，age=Y20-64，31 国，2015–2024，21 个 NACE 一级大类 A 至 U 加 TOTAL 与 NRP，缓存更新日期 %s。" % (out["dataset"]["employment"]["label"], out["dataset"]["employment"]["updated"]))
    L.append("- 事故：沿用阶段 2 面板 `industry_panel.csv` 主样本，D_GE4 268 国年 31 国（2024 年 30 国），FAT 214 国年 28 国（2024 年 23 国），事故份额 s_c 为 21 类合计分母。")
    L.append("- 就业份额 e_c = emp_c / 21 类就业合计，与事故份额同口径。")
    L.append("- 超额份额 Δ_c = s_c − e_c（百分点），表示事故份额高出就业份额的部分。")
    L.append("- 代表性比 R_c = s_c / e_c，等价于该行业每就业事故率与全部行业总率之比。R 大于 1 表示该行业在事故记录中占比高于其就业占比。")
    L.append("- 每 10 万就业人员事故率 r_c = 100 × n_c / emp_c（emp 为千人）。表中每 10 万就业率中位为国家等权中位数，合并发生率为 Σn_c / Σemp_c 的就业加权值，两者口径不同。")
    L.append("- 不相似指数 D = 0.5 × Σ|s_c − e_c|，衡量事故分布偏离就业结构的总体程度。")
    L.append("- 不确定性：国家整群 bootstrap，B=2000，seed=20261223，2024 年按国家重抽，合并样本按国家整群重抽，取 95% 百分位区间。配对变化与配对差用双侧符号检验。")
    L.append("")
    L.append("口径提醒：lfsa_egan2 是劳动力抽样调查，存在抽样误差。年龄限定 20–64 岁，而 ESAW 事故计数覆盖全部就业人员，分子分母年龄口径并不完全一致，发生率绝对水平只作相对对照，不外推为精确风险。LFS 中少数小类（T、U）在部分国家缺失，按 0 处理并在不相似指数中体现。")
    L.append("")
    L.append("## 3. 覆盖与样本")
    L.append("")
    L.append("- 就业分母覆盖：主样本 D_GE4 %d/%d 国年，FAT %d/%d 国年，每国年可得就业大类数最少 %d 个。" % (
        out["coverage"]["D_GE4"]["with_emp"], out["coverage"]["D_GE4"]["main_country_years"],
        out["coverage"]["FAT"]["with_emp"], out["coverage"]["FAT"]["main_country_years"], min_avail))
    L.append("- 2024 年 D_GE4 主样本 %d 国、FAT %d 国，就业 21 类合计与 TOTAL 之比中位 %.4f。" % (
        out["y2024"]["D_GE4"]["n"], out["y2024"]["FAT"]["n"], out["y2024"]["D_GE4"]["emp_ratio_median"]))
    L.append("")

    def table_block(title, block, sev):
        cat = block["categories"]
        L2 = ["### " + title, "",
              "| 类别 | 就业份额中位% | 事故份额中位% | 超额Δ pp（95% CI） | 代表性比 R（95% CI） | 每 10 万就业率中位 | 合并发生率 |",
              "|---|---|---|---|---|---|---|"]
        for c in KEY:
            x = cat[c]
            ci_d = x["ci95_delta"] if "ci95_delta" in x else None
            ci_r = x["ci95_R"] if "ci95_R" in x else None
            L2.append("| %s %s | %s | %s | %s（%s） | %s（%s） | %.1f | %.1f |" % (
                c, LABELS[c], pct(x["median_e"]), pct(x["median_s"]),
                ("%+.2f" % (x["median_delta"] * 100)), ci_pct(ci_d),
                ("%.2f" % x["median_R"]), ("%.2f 到 %.2f" % (ci_r[0], ci_r[1])) if ci_r else "无",
                x["median_rate_100k"], x["pooled_rate_100k"]))
        d = block["dissimilarity"]
        L2.append("")
        if "ci95_median" in d:
            L2.append("- 不相似指数 D 中位 %.3f（IQR %.3f 到 %.3f，95%% CI %.3f 到 %.3f，n=%d）。" % (
                d["median"], d["q1"], d["q3"], d["ci95_median"][0], d["ci95_median"][1], d["n"]))
        else:
            L2.append("- 不相似指数 D 中位 %.3f（IQR %.3f 到 %.3f，n=%d）。" % (d["median"], d["q1"], d["q3"], d["n"]))
        L2.append("")
        return L2

    L.append("## 4. 2024 年主样本：事故构成对就业结构的偏离")
    L.append("")
    L += table_block("D_GE4（30 国）", out["y2024"]["D_GE4"], "D_GE4")
    L += table_block("FAT（23 国）", out["y2024"]["FAT"], "FAT")
    L.append("## 5. 合并主样本（2015–2024，剔 2020）")
    L.append("")
    L += table_block("D_GE4（268 国年，31 国）", out["pooled_main"]["D_GE4"], "D_GE4")
    L += table_block("FAT（214 国年，28 国）", out["pooled_main"]["FAT"], "FAT")

    L.append("## 6. 2024 年同国 FAT 减 D_GE4：就业份额相同下的严重度梯度")
    L.append("")
    L.append("同国同年两种严重度共用同一就业分母，因此超额份额之差等于事故份额差。下表给配对差中位数、符号检验 p、两种严重度各自超额中位与 FAT 对 D_GE4 的代表性比之比。")
    L.append("")
    L.append("| 类别 | 配对差 pp | 符号检验 p | FAT 超额 pp | D_GE4 超额 pp | FAT/D_GE4 代表比 |")
    L.append("|---|---|---|---|---|---|")
    p24cat = out["paired_fat_minus_ge4_2024"]["categories"]
    for c in KEY:
        x = p24cat[c]
        L.append("| %s %s | %+.2f | %.4f | %+.2f | %+.2f | %.2f |" % (
            c, LABELS[c], x["median_diff"] * 100, x["sign_test_p"],
            x["median_delta_fat"] * 100, x["median_delta_ge4"] * 100, x["median_ratio_fat_over_ge4"]))
    L.append("")
    dd = out["paired_fat_minus_ge4_2024"]["dissimilarity_diff"]
    L.append("- 2024 年配对 D 中位：FAT %.3f，D_GE4 %.3f，差 %.3f。" % (
        dd["median_D_fat"], dd["median_D_ge4"], dd["median_diff"]))
    L.append("")

    L.append("## 7. 2015 → 2024 同国配对：事故份额变化有多少来自就业结构变化")
    L.append("")
    for sev in ("D_GE4", "FAT"):
        block = out["paired_2015_2024"][sev]
        L.append("### %s（%d 对）" % (sev, block["n_pairs"]))
        L.append("")
        L.append("| 类别 | 事故份额差 pp（95% CI） | 就业份额差 pp | 超额差 pp | 发生率差 /10万 | 代表性比差 | 超额差符号检验 p |")
        L.append("|---|---|---|---|---|---|---|")
        for c in KEY:
            x = block["categories"][c]
            L.append("| %s %s | %+.2f（%s） | %+.2f | %+.2f | %s | %s | %.4f |" % (
                c, LABELS[c], x["ds_median"] * 100, ci_pct(x.get("ci95_ds")),
                x["de_median"] * 100, x["ddelta_median"] * 100,
                ("%+.2f" % x["drate_median"]) if x["drate_median"] is not None else "无",
                ("%+.3f" % x["dR_median"]) if x["dR_median"] is not None else "无",
                x["ddelta_sign_test_p"]))
        L.append("")
        L.append("- 事故份额上升与下降国家数：%s" % "，".join(
            "%s 升%d降%d" % (c, block["categories"][c]["ds_up"], block["categories"][c]["ds_down"]) for c in KEY))
        L.append("")

    L.append("## 8. 对 Gate B P0.3 的回应要点")
    L.append("")
    x = out["y2024"]["FAT"]["categories"]["F"]
    y = out["y2024"]["D_GE4"]["categories"]["C"]
    z = out["y2024"]["D_GE4"]["categories"]["F"]
    L.append("- 2024 年 FAT 建筑业 F 事故份额中位 %s%%，就业份额中位 %s%%，超额 %+.2f pp，代表性比 %.2f（95%% CI %.2f 到 %.2f）。" % (
        pct(x["median_s"]), pct(x["median_e"]), x["median_delta"] * 100, x["median_R"],
        x["ci95_R"][0], x["ci95_R"][1]))
    L.append("- 2024 年 D_GE4 制造业 C 事故份额中位 %s%%，就业份额中位 %s%%，超额 %+.2f pp，代表性比 %.2f。" % (
        pct(y["median_s"]), pct(y["median_e"]), y["median_delta"] * 100, y["median_R"]))
    L.append("- 2024 年 D_GE4 建筑业 F 事故份额中位 %s%%，就业份额中位 %s%%，超额 %+.2f pp，代表性比 %.2f。" % (
        pct(z["median_s"]), pct(z["median_e"]), z["median_delta"] * 100, z["median_R"]))
    L.append("- 2015 → 2024 年 D_GE4 制造业 C 事故份额中位变化 %.2f pp，同期就业份额中位变化 %.2f pp，超额变化 %.2f pp（符号检验 p=%.4f）。" % (
        out["paired_2015_2024"]["D_GE4"]["categories"]["C"]["ds_median"] * 100,
        out["paired_2015_2024"]["D_GE4"]["categories"]["C"]["de_median"] * 100,
        out["paired_2015_2024"]["D_GE4"]["categories"]["C"]["ddelta_median"] * 100,
        out["paired_2015_2024"]["D_GE4"]["categories"]["C"]["ddelta_sign_test_p"]))
    L.append("- 该结果把事故构成从平表描述推进到与就业结构对照的相对风险分布，直接回应 Gate B 关于缺分母基准与增量不足的意见。")
    L.append("")
    L.append("## 9. 断言与复现")
    L.append("")
    L.append("- 断言 %d 项，失败 %d 项，详见 `results_employment_denominator.json` 的 assertions 与 assertions_all_ok。" % (n_assert, n_fail))
    L.append("- 全量国年就业份额与发生率见 `employment_panel.csv`（310 行，含 21 类就业份额、D_GE4 与 FAT 每 10 万就业率）。")
    L.append("- 复现：`python analyze_employment_denominator.py`，只读 `industry_panel.csv` 与 `_cache_emp` 离线缓存，不联网。")
    L.append("")
    L.append("## 10. 边界")
    L.append("")
    L.append("- 生态学横断面，就业分母来自抽样调查且年龄口径为 20–64 岁，发生率只作行业间相对对照，不估计个体风险。")
    L.append("- 事故计数只含有记录的事故，reporting 差异与自雇覆盖差异会同时影响分子与分母。")
    L.append("- 就业分母只解决劳动力构成基准，不能替代行业暴露强度或工时数据，后两者仍是本设计的残余混杂。")
    L.append("")
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")

    print("wrote", OUT_JSON.name, OUT_CSV.name, OUT_MD.name)
    print("assertions", n_assert, "fail", n_fail, "all_ok", out["assertions_all_ok"])
    return 0 if out["assertions_all_ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
