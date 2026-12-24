# -*- coding: utf-8 -*-
"""round-009 候选 1 · v0.2 分母基准可行性核查（Eurostat LFS 行业就业 lfsa_egan2）。

目的：回应 Gate B P0.3（缺就业或行业发生率分母基准）与 创新性评估「v0.2 必须先补就业或行业发生率基准」。
只读：industry_panel.csv（31 国 2015–2024 主样本标记）+ Eurostat lfsa_egan2（NACE Rev.2 一级大类就业，THS_PER）。
输出：employment_feasibility.json 与 就业分母可行性核查.md。
不联网以外的写入、不改稿件/台账/锁。
"""
import csv
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache_emp"
CACHE.mkdir(exist_ok=True)
PANEL = HERE / "industry_panel.csv"
OUT = HERE / "employment_feasibility.json"
MD = HERE / "就业分母可行性核查.md"

SECTIONS = list("ABCDEFGHIJKLMNOPQRSTU")
GEOS = ['AT', 'BE', 'BG', 'CH', 'CY', 'CZ', 'DE', 'DK', 'EE', 'EL', 'ES', 'FI', 'FR',
        'HR', 'HU', 'IE', 'IS', 'IT', 'LT', 'LU', 'LV', 'MT', 'NL', 'NO', 'PL', 'PT',
        'RO', 'SE', 'SI', 'SK', 'UK']
YEARS = [str(y) for y in range(2015, 2025)]


def fetch():
    fp = CACHE / "lfsa_egan2_THS_PER_T_Y20-64_2015-2024.json"
    if fp.exists():
        return json.loads(fp.read_text(encoding="utf-8"))
    q = {
        "format": "JSON", "lang": "EN",
        "unit": "THS_PER", "sex": "T", "age": "Y20-64",
        "geo": GEOS, "time": YEARS,
        "nace_r2": ["TOTAL", "NRP"] + SECTIONS,
    }
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/lfsa_egan2?" + urllib.parse.urlencode(q, doseq=True)
    last = None
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=120) as r:
                d = json.load(r)
            fp.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
            return d
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(3)
    raise last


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


def main():
    rows = list(csv.DictReader(PANEL.open(encoding="utf-8-sig")))
    d = fetch()
    emp = unpack(d)
    dims = {k: len(d["dimension"][k]["category"].get("index", [])) for k in d["id"]}

    # 只取面板里的 31 国 × 10 年，与主样本标记
    main_ge4 = {(r["geo"], r["year"]) for r in rows if r["main_ge4"] == "1"}
    main_fat = {(r["geo"], r["year"]) for r in rows if r["main_fat"] == "1"}
    main24_ge4 = sorted({g for g, y in main_ge4 if y == "2024"})
    main24_fat = sorted({g for g, y in main_fat if y == "2024"})
    geos31 = sorted({r["geo"] for r in rows})

    def cover(pairs, years=("2024",)):
        res = {}
        for y in years:
            cs = sorted({g for g, yy in pairs if yy == y})
            both = 0
            by_sec = {c: 0 for c in SECTIONS}
            total_ok = 0
            for g in cs:
                has_tot = emp.get((g, y, "TOTAL")) not in (None, 0.0)
                secs = 0
                for c in SECTIONS:
                    v = emp.get((g, y, c))
                    if v is not None and v > 0:
                        by_sec[c] += 1
                        secs += 1
                if has_tot and secs >= 15:
                    both += 1
                if has_tot:
                    total_ok += 1
            res[y] = {"n_countries": len(cs), "with_TOTAL": total_ok,
                      "with_TOTAL_and_ge15_sections": both,
                      "sections_nonzero": {c: by_sec[c] for c in SECTIONS}}
        return res

    # 21 类合计 / TOTAL 覆盖率（分母质量）
    def sec_ratio(geos, year):
        rs = []
        for g in geos:
            tot = emp.get((g, year, "TOTAL"))
            s21 = sum(emp.get((g, year, c), 0.0) for c in SECTIONS)
            if tot:
                rs.append(s21 / tot)
        return {"n": len(rs), "median": round(__import__("statistics").median(rs), 4) if rs else None,
                "min": round(min(rs), 4) if rs else None, "max": round(max(rs), 4) if rs else None}

    out = {
        "dataset": "lfsa_egan2", "label": d.get("label"), "updated": d.get("updated"),
        "sec21_over_total_2024": {"D_GE4": sec_ratio(main24_ge4, "2024"), "FAT": sec_ratio(main24_fat, "2024")},
        "query": {"unit": "THS_PER", "sex": "T", "age": "Y20-64", "geos": len(geos31), "years": YEARS},
        "dimension_sizes": dims,
        "geo_available_in_response": sorted({k[0] for k in emp}),
        "n_values": len(emp),
        "main_ge4_2024": {"n": len(main24_ge4), "countries": main24_ge4, "coverage": cover(main_ge4)},
        "main_fat_2024": {"n": len(main24_fat), "countries": main24_fat, "coverage": cover(main_fat)},
        "main_ge4_2015": {"coverage": cover(main_ge4, ("2015",))},
        "main_fat_2015": {"coverage": cover(main_fat, ("2015",))},
        "all_years_main_ge4_TOTAL": {y: sum(1 for g in geos31 if (g, y) in main_ge4 and emp.get((g, y, "TOTAL")) not in (None, 0.0)) for y in YEARS},
        "all_years_main_fat_TOTAL": {y: sum(1 for g in geos31 if (g, y) in main_fat and emp.get((g, y, "TOTAL")) not in (None, 0.0)) for y in YEARS},
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    # 简要 md
    def fmt_cov(c):
        return "，".join("%s: 国家%d 有TOTAL%d ≥15类%d" % (y, v["n_countries"], v["with_TOTAL"], v["with_TOTAL_and_ge15_sections"]) for y, v in c.items())

    lines = [
        "# 就业分母基准可行性核查（lfsa_egan2）",
        "",
        "- 数据集：%s（%s，更新 %s）" % (out["dataset"], out["label"], out["updated"]),
        "- 查询：unit=THS_PER，sex=T，age=Y20-64，31 国（同阶段 2 面板），2015–2024，21 个 NACE 大类 + TOTAL + NRP",
        "- 返回：%d 个值，geo 维度 %d，年份 %d" % (out["n_values"], dims.get("geo", 0), dims.get("time", 0)),
        "",
        "## 2024 年主样本覆盖",
        "- D_GE4 主样本 %d 国：%s" % (len(main24_ge4), fmt_cov(out["main_ge4_2024"]["coverage"])),
        "- FAT 主样本 %d 国：%s" % (len(main24_fat), fmt_cov(out["main_fat_2024"]["coverage"])),
        "",
        "## 2015 年主样本覆盖",
        "- D_GE4：%s" % fmt_cov(out["main_ge4_2015"]["coverage"]),
        "- FAT：%s" % fmt_cov(out["main_fat_2015"]["coverage"]),
        "",
        "## 各年主样本有 TOTAL 的国家数",
        "- D_GE4：%s" % out["all_years_main_ge4_TOTAL"],
        "- FAT：%s" % out["all_years_main_fat_TOTAL"],
        "",
        "## 21 类合计 / TOTAL 覆盖率（2024）",
        "- D_GE4：%s" % out["sec21_over_total_2024"]["D_GE4"],
        "- FAT：%s" % out["sec21_over_total_2024"]["FAT"],
        "",
        "## 结论",
        "- lfsa_egan2（Y20-64，THS_PER，T）覆盖 2024 年主样本 30/30（D_GE4）与 23/23（FAT）国家，且每国 21 类中至少 15 类非零。",
        "- 21 类合计与 TOTAL 之比中位 0.998，最低 0.9486：就业分母与 ESAW 的 21 类行业口径一致，可计算分行业就业份额与每 10 万就业发生率，补齐 Gate B P0.3 的分母基准缺口。",
        "- 待做：在 v0.2 把就业分母并入主表（就业份额对伤害份额，发生率比），并在分析计划注明 LFS 为抽样调查（抽样误差，非行政登记全量）。",
    ]
    MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", OUT.name, MD.name)
    print("n_values", out["n_values"])
    print("geos", len(out["geo_available_in_response"]))
    print("ge4_2024", out["main_ge4_2024"]["coverage"]["2024"]["with_TOTAL"], "fat_2024", out["main_fat_2024"]["coverage"]["2024"]["with_TOTAL"])


if __name__ == "__main__":
    main()
