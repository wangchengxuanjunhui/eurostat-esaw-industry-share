# -*- coding: utf-8 -*-
"""round-009 候选 1 阶段 2 v0.2 增补（回应 Gate B P0.2/P0.3/P1.2/P1.3/P1.4/P2.3）。

离线只读 industry_panel.csv 与 results_stage2.json（不联网，不改原结果）：
  results_v02_addendum.json   新增对账量：2024 主样本非零国家数、零中位单元、EU-27 全 21 类份额、2024 FAT 样本级联
  Table_S1 不变（阶段 2 已含全量国年计数与份额）

断言均来自两文件本身，不引入外部数据。
"""
import csv
import json
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
PANEL = HERE / "industry_panel.csv"
RES2 = HERE / "results_stage2.json"
OUT = HERE / "results_v02_addendum.json"

SEC = list("ABCDEFGHIJKLMNOPQRSTU")
KEY = ["A", "C", "F", "G", "H", "Q"]
PANEL_B = ["A", "C", "F", "G", "H", "N", "Q"]

rows = list(csv.DictReader(PANEL.open(encoding="utf-8-sig")))
res = json.loads(RES2.read_text(encoding="utf-8"))
assert res["assertions_all_ok"] is True

assertions = []


def check(name, ok, detail=""):
    assertions.append({"name": name, "ok": bool(ok), "detail": str(detail)})
    if not ok:
        print("FAIL:", name, detail)


def r4(x):
    return round(x, 4)


# 1) 2024 主样本每类非零国家数
nonzero = {}
zero_cells = {}
for sev, suf, flag in (("D_GE4", "ge4", "main_ge4"), ("FAT", "fat", "main_fat")):
    rr = [r for r in rows if r["year"] == "2024" and r[flag] == "1"]
    n = len(rr)
    nz = {}
    for c in SEC:
        vals = [float(r["share_%s_%s" % (c.lower(), suf)]) for r in rr]
        nz[c] = sum(1 for v in vals if v > 0)
        med = st.median(vals)
        check("nonzero.%s.%s<=n" % (sev, c), 0 <= nz[c] <= n, (nz[c], n))
        if round(med * 100, 2) == 0.0:
            zero_cells.setdefault(sev, []).append({"cat": c, "median": r4(med), "nonzero": nz[c], "n": n})
    nonzero[sev] = {"n": n, "counts": nz}

check("nonzero.D_GE4.n", nonzero["D_GE4"]["n"] == 30, nonzero["D_GE4"]["n"])
check("nonzero.FAT.n", nonzero["FAT"]["n"] == 23, nonzero["FAT"]["n"])
check("nonzero.D_GE4.A", nonzero["D_GE4"]["counts"]["A"] == 30)
check("nonzero.D_GE4.C", nonzero["D_GE4"]["counts"]["C"] == 30)
check("nonzero.D_GE4.F", nonzero["D_GE4"]["counts"]["F"] == 30)
check("nonzero.D_GE4.G", nonzero["D_GE4"]["counts"]["G"] == 30)
check("nonzero.D_GE4.H", nonzero["D_GE4"]["counts"]["H"] == 30)
check("nonzero.D_GE4.Q", nonzero["D_GE4"]["counts"]["Q"] == 30)
check("nonzero.D_GE4.T", nonzero["D_GE4"]["counts"]["T"] == 16)
check("nonzero.D_GE4.U", nonzero["D_GE4"]["counts"]["U"] == 15)
fat_expect = {"A": 22, "C": 22, "F": 23, "G": 23, "H": 23, "N": 21, "Q": 14,
              "J": 8, "K": 7, "L": 7, "R": 11, "S": 10, "T": 4, "U": 0}
for c, exp in fat_expect.items():
    check("nonzero.FAT.%s" % c, nonzero["FAT"]["counts"][c] == exp, nonzero["FAT"]["counts"][c])

panel_b_nonzero = {
    sev: {c: nonzero[sev]["counts"][c] for c in PANEL_B}
    for sev in ("D_GE4", "FAT")
}
check("panel_b.D_GE4", panel_b_nonzero["D_GE4"] == {c: 30 for c in PANEL_B})
check("panel_b.FAT", panel_b_nonzero["FAT"] == {"A": 22, "C": 22, "F": 23, "G": 23, "H": 23, "N": 21, "Q": 14})

# 2) 零中位单元（Table 2 0.00% 为精确中位 0）
zc = {sev: {d["cat"]: d for d in zero_cells.get(sev, [])} for sev in ("D_GE4", "FAT")}
check("zero.D_GE4.list", sorted(zc["D_GE4"]) == ["T", "U"], sorted(zc["D_GE4"]))
check("zero.FAT.list", sorted(zc["FAT"]) == ["J", "K", "L", "R", "S", "T", "U"], sorted(zc["FAT"]))
check("zero.D_GE4.T_nonzero", zc["D_GE4"]["T"]["nonzero"] == 16)
check("zero.D_GE4.U_nonzero", zc["D_GE4"]["U"]["nonzero"] == 15)
check("zero.FAT.J_nonzero", zc["FAT"]["J"]["nonzero"] == 8)
check("zero.FAT.U_nonzero", zc["FAT"]["U"]["nonzero"] == 0)

# 3) EU-27 2024 全 21 类份额（来自阶段 2 eu27_benchmark，Eurostat 发布 EU27_2020 聚合）
eu = res["eu27_benchmark"]["2024"]
eu27_share21 = {c: r4(eu["D_GE4"]["share21"][c]) for c in SEC}
eu27_share21_fat = {c: r4(eu["FAT"]["share21"][c]) for c in SEC}
for c in SEC:
    check("eu27.D_GE4.%s" % c, eu27_share21[c] is not None)
    check("eu27.FAT.%s" % c, eu27_share21_fat[c] is not None)
check("eu27.D_GE4.C", eu27_share21["C"] == 0.1848, eu27_share21["C"])
check("eu27.D_GE4.F", eu27_share21["F"] == 0.1278, eu27_share21["F"])
check("eu27.FAT.F", eu27_share21_fat["F"] == 0.2330, eu27_share21_fat["F"])
check("eu27.FAT.H", eu27_share21_fat["H"] == 0.1613, eu27_share21_fat["H"])
check("eu27.D_GE4.U_zero", eu27_share21["U"] == 0.0, eu27_share21["U"])
# 21 类合计应约等于 1（EU-27 share21 按 21 类和为分母）
check("eu27.D_GE4.sum1", abs(sum(eu27_share21.values()) - 1.0) < 0.0006, sum(eu27_share21.values()))
check("eu27.FAT.sum1", abs(sum(eu27_share21_fat.values()) - 1.0) < 0.0006, sum(eu27_share21_fat.values()))
check("eu27.top5.D_GE4", eu["D_GE4"]["top5"] == ["C", "F", "G", "Q", "H"], eu["D_GE4"]["top5"])
check("eu27.top5.FAT", eu["FAT"]["top5"] == ["F", "H", "C", "A", "G"], eu["FAT"]["top5"])

# 4) 2024 FAT 样本级联：valid 30 -> min20 24 -> main 23
sf = res["sample_flow"]
check("cascade.valid2024", sf["fat_valid_2024"] == 30, sf["fat_valid_2024"])
check("cascade.min20_2024", sf["fat_min20_2024"] == 24, sf["fat_min20_2024"])
check("cascade.main_2024", sf["fat_main_2024"] == 23, sf["fat_main_2024"])
check("cascade.excluded7", len(res["excluded_2024"]["FAT"]) == 7, len(res["excluded_2024"]["FAT"]))

out = {
    "generated": "2026-12-24",
    "source": "industry_panel.csv + results_stage2.json (offline, read-only)",
    "seed": res["seed"],
    "nonzero_2024_main": nonzero,
    "panel_b_nonzero": panel_b_nonzero,
    "zero_median_cells_2024_main": zc,
    "eu27_2024_share21": {"D_GE4": eu27_share21, "FAT": eu27_share21_fat},
    "eu27_definition": "Eurostat-published EU27_2020 aggregate in the same tables (27 EU member states), used as published",
    "fat_2024_sample_cascade": {"valid": 30, "min20": 24, "main": 23},
    "assertions": assertions,
    "assertions_all_ok": all(a["ok"] for a in assertions),
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("ASSERTIONS: %d total, %d failed" % (len(assertions), sum(1 for a in assertions if not a["ok"])))
print("WROTE", OUT)
raise SystemExit(0 if out["assertions_all_ok"] else 1)
