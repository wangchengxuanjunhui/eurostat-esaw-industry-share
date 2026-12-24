# -*- coding: utf-8 -*-
"""round-009 候选 1 · ESAW 行业构成与严重度梯度（hsw_n2_01 / hsw_n2_02）阶段 1 数据核查。

离线只读 `_cache/hsw_n2_01_NR_all.json` 与 `_cache/hsw_n2_02_NR_all.json`，结果写 stage1_industry_check.json。
核查：
  1. 维度、时间范围、NACE 分类（21 个一级大类 A–U、TOTAL、UNK、A_C-N）、geo；
  2. 全部年份国家年覆盖（NR）；
  3. 21 大类合计与 TOTAL 的覆盖比、UNK 份额；
  4. 2024 年（与 2015 首年对照）各行业份额（D_GE4 与 FAT）：中位、IQR、最小最大国家；
  5. 2015→2024 同国配对份额变化；
  6. 2024 年 FAT/D_GE4 TOTAL 计数分布与最低门槛；
  7. status 旗标逐年统计；
  8. 2024 年逐国 D_GE4/FAT 主要行业份额与排序。
"""
import json, collections, statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
OUT = HERE / "stage1_industry_check.json"

SECTIONS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
            "N", "O", "P", "Q", "R", "S", "T", "U"]
SEV = {"D_GE4": "hsw_n2_01_NR_all.json", "FAT": "hsw_n2_02_NR_all.json"}


def unpack(d):
    ids = d["id"]; sizes = d["size"]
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
    rows = []
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
        rows.append((pos, rec, v))
    return rows


def is_country(g):
    return len(g) == 2 and g.isalpha() and g.isupper()


def q1q3(vals):
    sv = sorted(vals); n = len(sv)
    if n == 0:
        return None, None
    return round(sv[int(0.25 * (n - 1))], 4), round(sv[int(0.75 * (n - 1))], 4)


def med(vals):
    return round(st.median(vals), 4) if vals else None


def load_all():
    out = {}
    for sev, fn in SEV.items():
        d = json.loads((CACHE / fn).read_bytes().decode("utf-8"))
        rows = unpack(d)
        data = collections.defaultdict(dict)  # (geo,time) -> nace -> float
        pos2rec = {}
        for pos, rec, v in rows:
            pos2rec[pos] = rec
            if is_country(rec["geo"]):
                data[(rec["geo"], rec["time"])][rec["nace_r2"]] = float(v)
        status = d.get("status") or {}
        flag_year = collections.Counter()
        flag_geo_year = collections.defaultdict(set)
        country_status = 0
        agg_status = 0
        geo_unc = collections.defaultdict(set)
        for k, fl in status.items():
            rec = pos2rec[int(k)]
            if is_country(rec["geo"]):
                country_status += 1
                flag_year[(rec["time"], fl)] += 1
                flag_geo_year[fl].add((rec["geo"], rec["time"]))
                geo_unc[fl].add(rec["geo"])
            else:
                agg_status += 1
        out[sev] = {
            "raw": d, "rows": rows, "data": data,
            "status_flags": {
                "total_status_cells": len(status),
                "country_status_cells": country_status,
                "agg_status_cells": agg_status,
                "by_flag_country_cells": {fl: len(v) for fl, v in sorted(flag_geo_year.items())},
                "by_flag_countries": {fl: sorted(v) for fl, v in sorted(geo_unc.items())},
                "by_year_flag": {"%s|%s" % k: v for k, v in sorted(flag_year.items())},
            },
        }
    return out


def main():
    ds = load_all()
    out = {"generated": "2026-12-24", "source": "Eurostat dissemination API (JSON-stat 2.0), hsw_n2_01 & hsw_n2_02"}

    # ---- 1. 元数据 ----
    meta = {}
    for sev in SEV:
        raw = ds[sev]["raw"]
        dims = raw["dimension"]
        time_idx = dims["time"]["category"]["index"]
        if isinstance(time_idx, list):
            time_idx = {k: i for i, k in enumerate(time_idx)}
        years = sorted(time_idx, key=lambda k: time_idx[k])
        nace_cat = dims["nace_r2"]["category"]
        nace_lbl = nace_cat.get("label", {})
        geo_lbl = {k: v for k, v in dims["geo"]["category"].get("label", {}).items() if is_country(k)}
        meta[sev] = {
            "id": raw.get("extension", {}).get("id"),
            "label": raw.get("label"),
            "updated": raw.get("updated"),
            "dimensions": raw["id"],
            "sizes": raw["size"],
            "years": years,
            "nace_total_codes": len(nace_cat.get("index", {})),
            "sections": {k: nace_lbl.get(k) for k in SECTIONS},
            "special_labels": {k: nace_lbl.get(k) for k in ["TOTAL", "UNK", "A_C-N"]},
            "geo_countries": sorted(geo_lbl),
            "geo_aggregates": [g for g in dims["geo"]["category"]["index"] if not is_country(g)],
            "sex_labels": dims.get("sex", {}).get("category", {}).get("label", {}),
            "unit_labels": dims.get("unit", {}).get("category", {}).get("label", {}),
            "freq_labels": dims.get("freq", {}).get("category", {}).get("label", {}),
        }
    out["datasets"] = meta
    out["doi"] = {"hsw_n2_01": "10.2908/HSW_N2_01", "hsw_n2_02": "10.2908/HSW_N2_02"}

    # ---- 2. 年份/国家覆盖与份额 ----
    years = meta["D_GE4"]["years"]
    y_first, y_last = years[0], years[-1]
    share_section = {}  # (sev, year) -> {geo: {sec:share}}
    share_total = {}
    coverage = {}
    for sev in SEV:
        data = ds[sev]["data"]
        ratios = []; unks = []; n_by_year = {}
        share_section[sev] = {}
        share_total[sev] = {}
        for y in years:
            n = 0
            sh_sec = {}; sh_tot = {}
            for (g, t), dd in data.items():
                if t != y:
                    continue
                total = dd.get("TOTAL")
                if total is None or total <= 0:
                    continue
                n += 1
                s21 = sum(dd.get(k, 0.0) or 0.0 for k in SECTIONS)
                unk = dd.get("UNK", 0.0) or 0.0
                ratios.append(s21 / total)
                unks.append(unk / total)
                if s21 > 0:
                    sh_sec[g] = {k: (dd.get(k, 0.0) or 0.0) / s21 for k in SECTIONS}
                    sh_tot[g] = {k: (dd.get(k, 0.0) or 0.0) / total for k in SECTIONS}
            n_by_year[y] = n
            share_section[sev][y] = sh_sec
            share_total[sev][y] = sh_tot
        coverage[sev] = {
            "n_country_years_with_TOTAL": len(ratios),
            "n_by_year": n_by_year,
            "sections_over_total_median": med(ratios),
            "sections_over_total_q1": q1q3(ratios)[0],
            "sections_over_total_q3": q1q3(ratios)[1],
            "frac_ge_0.95": round(sum(1 for x in ratios if x >= 0.95) / len(ratios), 4) if ratios else None,
            "frac_ge_0.99": round(sum(1 for x in ratios if x >= 0.99) / len(ratios), 4) if ratios else None,
            "unk_share_median": med(unks),
            "unk_share_q3": q1q3(unks)[1],
            "frac_unk_le_0.20": round(sum(1 for x in unks if x <= 0.20) / len(unks), 4) if unks else None,
            "n_by_year_sum_lt_total": {
                y: sum(1 for (g, t), dd in ds[sev]["data"].items()
                       if t == y and dd.get("TOTAL") and
                       sum(dd.get(k, 0.0) or 0.0 for k in SECTIONS) < dd["TOTAL"] - 0.5)
                for y in years
            },
        }
    out["coverage"] = coverage

    # ---- 3. 年份份额摘要 ----
    def year_summary(sev, y, min_total=None, denom="section"):
        src = share_section[sev][y] if denom == "section" else share_total[sev][y]
        rows_y = []
        for g, sh in src.items():
            if min_total is not None:
                tot = (ds[sev]["data"].get((g, y), {}).get("TOTAL") or 0)
                if tot < min_total:
                    continue
            rows_y.append((g, sh))
        summary = {}
        for k in SECTIONS:
            vals = [sh[k] for _, sh in rows_y]
            if not vals:
                summary[k] = {"median": None}
                continue
            summary[k] = {
                "median": med(vals), "q1": q1q3(vals)[0], "q3": q1q3(vals)[1],
                "min": round(min(vals), 4), "max": round(max(vals), 4),
                "min_geo": min(rows_y, key=lambda r: r[1][k])[0],
                "max_geo": max(rows_y, key=lambda r: r[1][k])[0],
            }
        ranked = sorted(SECTIONS, key=lambda k: summary[k]["median"] or 0, reverse=True)
        return {"n_countries": len(rows_y), "ranked": ranked, "by_cat": summary,
                "shares": {g: {k: round(v, 4) for k, v in sh.items()} for g, sh in rows_y}}

    out["y_summary"] = {}
    for y in [y_first, "2020", y_last]:
        if y not in years:
            continue
        out["y_summary"][y] = {}
        for sev in SEV:
            out["y_summary"][y][sev] = year_summary(sev, y)
            out["y_summary"][y][sev + "_total_denom"] = year_summary(sev, y, denom="total")
    out["y_last_fat_min20"] = year_summary("FAT", y_last, min_total=20)
    out["y_last_fat_min10"] = year_summary("FAT", y_last, min_total=10)
    out["y_last_fat_min30"] = year_summary("FAT", y_last, min_total=30)
    out["y_last_ge4_min50"] = year_summary("D_GE4", y_last, min_total=50)

    # ---- 4. 年度中位趋势 ----
    trend = {}
    for sev in SEV:
        trend[sev] = {}
        for y in years:
            rows_y = share_section[sev][y]
            trend[sev][y] = {"n": len(rows_y)}
            for k in SECTIONS[:]:
                med_k = med([sh[k] for sh in rows_y.values()])
                if med_k is not None:
                    trend[sev][y][k + "_median"] = med_k
    out["trend_medians"] = trend

    # ---- 5. 首年→末年同国配对变化 ----
    pair = {}
    for sev in SEV:
        s0 = share_section[sev].get(y_first, {})
        s1 = share_section[sev].get(y_last, {})
        common = sorted(set(s0) & set(s1))
        rec = {"n_paired": len(common), "countries": common}
        for k in SECTIONS:
            diffs = [s1[g][k] - s0[g][k] for g in common]
            rec[k] = {"diff_median": med(diffs),
                      "n_up": sum(1 for d in diffs if d > 0),
                      "n_down": sum(1 for d in diffs if d < 0)}
        pair[sev] = rec
    out["paired_first_last"] = {"y0": y_first, "y1": y_last, "by_sev": pair}

    # ---- 6. 同国年 FAT − D_GE4 配对差（末年与合并） ----
    def paired_fat_ge4(y=None):
        res = {}; n_pairs = 0; countries = set()
        diffs_all = collections.defaultdict(list)
        for g in sorted(meta["D_GE4"]["geo_countries"]):
            if y is not None:
                yrs = [y]
            else:
                yrs = years
            for yy in yrs:
                a = share_section["FAT"].get(yy, {}).get(g)
                b = share_section["D_GE4"].get(yy, {}).get(g)
                if a is None or b is None:
                    continue
                # FAT 侧要求 TOTAL >= 20，与非致死侧保持同样国家年口径
                tot_f = ds["FAT"]["data"].get((g, yy), {}).get("TOTAL") or 0
                if tot_f < 20:
                    continue
                n_pairs += 1; countries.add(g)
                for k in SECTIONS:
                    diffs_all[k].append(a[k] - b[k])
        res["n_pairs"] = n_pairs
        res["n_countries"] = len(countries)
        res["by_cat"] = {k: {"diff_median": med(v),
                             "n_pos": sum(1 for d in v if d > 0),
                             "n": len(v)} for k, v in diffs_all.items()}
        return res

    out["fat_minus_ge4_last"] = paired_fat_ge4(y_last)
    out["fat_minus_ge4_pooled_min20"] = paired_fat_ge4(None)

    # ---- 7. 计数分布与门槛 ----
    counts = {}
    for sev in SEV:
        by_year = {}
        for y in [y_first, "2020", y_last]:
            if y not in years:
                continue
            tot = {}
            for (g, t), dd in ds[sev]["data"].items():
                if t == y and dd.get("TOTAL") is not None:
                    tot[g] = dd["TOTAL"]
            vals = sorted(tot.values())
            by_year[y] = {
                "n": len(vals), "median": med(vals),
                "min": min(vals) if vals else None, "max": max(vals) if vals else None,
                "lt10": sum(1 for v in vals if v < 10),
                "lt20": sum(1 for v in vals if v < 20),
                "lt30": sum(1 for v in vals if v < 30),
                "lt50": sum(1 for v in vals if v < 50),
                "smallest": sorted(tot.items(), key=lambda kv: kv[1])[:8],
            }
        counts[sev] = by_year
    out["counts"] = counts

    # ---- 8. 末年逐国主要行业份额 ----
    out["country_last"] = {}
    for sev in SEV:
        out["country_last"][sev] = {}
        for g, sh in share_section[sev].get(y_last, {}).items():
            dd = ds[sev]["data"].get((g, y_last), {})
            total = dd.get("TOTAL")
            s21 = sum(dd.get(k, 0.0) or 0.0 for k in SECTIONS)
            unk = dd.get("UNK")
            top = sorted(SECTIONS, key=lambda k: sh[k], reverse=True)[:3]
            out["country_last"][sev][g] = {
                "total": total, "sections_sum": s21, "unk": unk,
                "unk_share_of_total": round((unk or 0.0) / total, 4) if total else None,
                "top3": [{"cat": k, "share": round(sh[k], 4)} for k in top],
                "shares": {k: round(sh[k], 4) for k in SECTIONS},
            }

    # ---- 9. 高 UNK 清单（末年） ----
    out["high_unk_last"] = {}
    for sev in SEV:
        rows_u = []
        for (g, t), dd in ds[sev]["data"].items():
            if t == y_last and dd.get("TOTAL"):
                u = (dd.get("UNK") or 0.0) / dd["TOTAL"]
                rows_u.append((g, round(u, 4), dd.get("TOTAL"), dd.get("UNK")))
        rows_u.sort(key=lambda x: -x[1])
        out["high_unk_last"][sev] = [{"geo": g, "unk_share": u, "total": tot, "unk": unk}
                                     for g, u, tot, unk in rows_u if u >= 0.20]

    # ---- 10. 旗标与关键结构 ----
    out["status_flags"] = {sev: ds[sev]["status_flags"] for sev in SEV}
    out["structure_check"] = {}
    for sev in SEV:
        data = ds[sev]["data"]
        ok = 0; tot = 0; diff = []
        for (g, t), dd in data.items():
            if dd.get("TOTAL") is not None:
                tot += 1
                s21 = sum(dd.get(k, 0.0) or 0.0 for k in SECTIONS)
                diff.append(dd["TOTAL"] - s21)
        out["structure_check"][sev] = {
            "n_total_cells": tot,
            "median_total_minus_sum21": med(diff) if diff else None,
            "min_total_minus_sum21": round(min(diff), 2) if diff else None,
            "max_total_minus_sum21": round(max(diff), 2) if diff else None,
        }

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    print("written", OUT)
    for sev in SEV:
        m = meta[sev]
        print(sev, "years", m["years"][0], "-", m["years"][-1], "n", len(m["years"]),
              "updated", m["updated"], "countries", len(m["geo_countries"]))
        print("  coverage", json.dumps({k: v for k, v in coverage[sev].items() if k != "n_by_year"}))
        print("  flags", ds[sev]["status_flags"]["by_flag_country_cells"])
        print("  structure", out["structure_check"][sev])
    for sev in SEV:
        ys = out["y_summary"][y_last][sev]
        print(y_last, sev, "n", ys["n_countries"], "rank", ys["ranked"][:8])
        for k in ys["ranked"][:8]:
            c = ys["by_cat"][k]
            print("   ", k, c["median"], c["q1"], c["q3"], c["min_geo"], c["max_geo"])
    print("fat min20", out["y_last_fat_min20"]["n_countries"], out["y_last_fat_min20"]["ranked"][:5])
    print("paired 2015-2024", {sev: (pair[sev]["n_paired"], {k: pair[sev][k] for k in ["C", "F", "Q", "A", "H"]}) for sev in SEV})
    print("FAT-D_GE4 last", out["fat_minus_ge4_last"]["n_pairs"], out["fat_minus_ge4_last"]["n_countries"])
    for k in ["F", "A", "H", "C", "Q"]:
        c = out["fat_minus_ge4_last"]["by_cat"][k]
        print("   ", k, c)
    print("counts", json.dumps(out["counts"]["FAT"].get(y_last), ensure_ascii=False)[:400])


if __name__ == "__main__":
    main()
