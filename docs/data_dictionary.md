# 阶段 2 · 数据字典：Eurostat ESAW 行业构成与严重度梯度面板（2015–2024）

> 2026-12-24 ｜ round-009 候选 1 ｜ 离线构建自阶段 1 缓存 `../阶段1-Eurostat行业/_cache/hsw_n2_01_NR_all.json` 与 `hsw_n2_02_NR_all.json`（只读 Eurostat dissemination API 原始响应）
> 脚本：`build_industry_panel.py` → `industry_panel.csv`、`Table_S1_country_year_full.csv`、`results_stage2.json`

## 1. 数据来源与请求口径

- 非致死数据集：Eurostat ESAW `hsw_n2_01`，代码 HSW_N2_01，标题 "Non-fatal accidents at work by NACE Rev. 2 activity and sex"，DOI 10.2908/HSW_N2_01，API 更新时间 2026-10-21。
- 致死数据集：Eurostat ESAW `hsw_n2_02`，代码 HSW_N2_02，标题 "Fatal Accidents at work by NACE Rev. 2 activity"，DOI 10.2908/HSW_N2_02，API 更新时间 2026-10-21。
- 筛选：`freq=A`（年度），`unit=NR`（事故计数），`nace_r2` 取 21 个一级大类 A–U 与 `TOTAL`、`UNK`（原始 112 个 NACE 类别中保留这三层，细分大类与 `A_C-N` 合计不入分析），`sex=T`（仅 hsw_n2_01 有此维），`geo` 取两字母国家代码，`time` 为 2015–2024 共 10 年。
- `D_GE4`：非致死事故（事故后至少 4 个完整日历日缺勤）官方计数，来自 hsw_n2_01。`FAT`：致死事故（事故后 1 年内死亡）官方计数，来自 hsw_n2_02。
- 31 国：AT BE BG CH CY CZ DE DK EE EL ES FI FR HR HU IE IS IT LT LU LV MT NL NO PL PT RO SE SI SK UK。UK 在 2019 年起不再有数据，故 2015–2018 年每年 31 国，2019–2024 年每年 30 国。

## 2. NACE Rev. 2 一级大类（21 类，主分析类别）

| 代码 | 名称 |
|---|---|
| A | Agriculture, forestry and fishing |
| B | Mining and quarrying |
| C | Manufacturing |
| D | Electricity, gas, steam and air conditioning supply |
| E | Water supply, sewerage, waste management and remediation activities |
| F | Construction |
| G | Wholesale and retail trade, repair of motor vehicles and motorcycles |
| H | Transportation and storage |
| I | Accommodation and food service activities |
| J | Information and communication |
| K | Financial and insurance activities |
| L | Real estate activities |
| M | Professional, scientific and technical activities |
| N | Administrative and support service activities |
| O | Public administration and defence, compulsory social security |
| P | Education |
| Q | Human health and social work activities |
| R | Arts, entertainment and recreation |
| S | Other service activities |
| T | Activities of households as employers, undifferentiated goods- and services-producing activities of households for own use |
| U | Activities of extraterritorial organisations and bodies |

- `TOTAL`：全部经济活动合计，官方上报事故总数，作为分母敏感性口径。
- `UNK`：未知 NACE 活动的事故数，单独报告，不计入 21 类。

## 3. 口径定义

- 主分母：21 个一级大类合计 `s21 = sum(A..U)`。`share_c = n_c / s21`。
- 敏感性分母：官方 `TOTAL`。`tshare_c = n_c / TOTAL`。
- `UNK` 份额 `unk_share = UNK / TOTAL`。残差 `resid = TOTAL - s21`，残差份额 `resid_share = 1 - s21 / TOTAL`。覆盖比 `cov = s21 / TOTAL`。
- `valid`：`TOTAL > 0` 且 `s21 > 0`。
- `main_ge4`：`valid`、`unk_share <= 0.20`、`flag_b = 0`。
- `main_fat`：`valid`、`unk_share <= 0.20`、`flag_b = 0`、`total_fat >= 20`。
- `b` 旗标：Eurostat 时间序列断点标记。按国家年取两数据集并集，共 36 个国年：2017 年 2 国（DE FR）、2019 年 1 国（ES）、2020 年 30 国、2022 年 1 国（FR）、2023 年 2 国（EL NO）。2015 与 2024 两年无 b 旗标。
- `p` 旗标：临时值标记，仅 EL 2023（D_GE4），单独记录，main 判定只依据 b 旗标。
- 主配对年份：2015 与 2024，两端均在主样本才配对。2015 无 b 旗标，2024 无 b 旗标。

## 4. 面板规模

- 网格：31 国 × 10 年 = 310 个国年。
- `D_GE4`：有 TOTAL 大于 0 的 304 个国年，全部 valid。主样本 `main_ge4` 268 个国年、31 国，2024 年 30 国。
- `FAT`：有 TOTAL 大于 0 的 304 个国年，全部 valid。主样本 `main_fat` 214 个国年、28 国，2024 年 23 国。另有 `fat_min20`（valid 且 TOTAL >= 20，不筛 UNK 与旗标）合并 247 个国年、2024 年 24 国。
- `industry_panel.csv`：310 行 × 151 列，主分析字段。
- `Table_S1_country_year_full.csv`：310 行 × 153 列，即面板字段加 `excl_ge4`、`excl_fat` 两列排除原因。
- `results_stage2.json` 的 `assertions` 存 72 项与阶段 1 对账断言，全部通过。

## 5. 字段说明（industry_panel.csv）

| 字段 | 类型 | 说明 |
|---|---|---|
| geo | 字符 | 两字母国家代码 |
| year | 整数 | 年份，2015–2024 |
| flag_b | 0/1 | 该国年任一数据集单元格带 b 旗标，共 36 个国年 |
| flag_p | 0/1 | 该国年带 p 旗标，仅 EL 2023 |
| total_ge4 / total_fat | 数值 | 两严重度的官方 TOTAL 计数 |
| sum21_ge4 / sum21_fat | 数值 | 21 个一级大类计数合计 |
| unk_ge4 / unk_fat | 数值 | UNK 计数 |
| unk_share_ge4 / unk_share_fat | 数值 | UNK 份额 `UNK / TOTAL` |
| resid_ge4 / resid_fat | 数值 | 残差 `TOTAL - 21 类合计` |
| cov_ge4 / cov_fat | 数值 | 覆盖比 `21 类合计 / TOTAL` |
| resid_share_ge4 / resid_share_fat | 数值 | 残差份额 `1 - 覆盖比` |
| n_a_ge4 … n_u_ge4 | 数值 | D_GE4 各类别计数，共 21 列 |
| share_a_ge4 … share_u_ge4 | 数值 | D_GE4 各类别占 21 类合计的份额（主分母），共 21 列 |
| tshare_a_ge4 … tshare_u_ge4 | 数值 | D_GE4 各类别占 TOTAL 的份额（敏感性分母），共 21 列 |
| valid_ge4 | 0/1 | `TOTAL > 0` 且 `21 类合计 > 0` |
| main_ge4 | 0/1 | D_GE4 主样本：`valid_ge4 = 1`、`unk_share_ge4 <= 0.20`、`flag_b = 0` |
| main_ge4_b_incl | 0/1 | 敏感性用：`valid_ge4 = 1`、`unk_share_ge4 <= 0.20`，不剔 b 旗标年 |
| n_a_fat … n_u_fat、share_a_fat … share_u_fat、tshare_a_fat … tshare_u_fat | 数值 | FAT 的 21 类计数、主分母份额与 TOTAL 分母份额 |
| valid_fat | 0/1 | FAT 的 `TOTAL > 0` 且 `21 类合计 > 0` |
| fat_min20 | 0/1 | `valid_fat = 1` 且 `total_fat >= 20` |
| main_fat | 0/1 | FAT 主样本：`valid_fat = 1`、`unk_share_fat <= 0.20`、`flag_b = 0`、`total_fat >= 20` |
| main_fat_b_incl | 0/1 | 敏感性用：`valid_fat = 1`、`unk_share_fat <= 0.20`、`total_fat >= 20`，不剔 b 旗标年 |
| excl_ge4（仅 Table S1） | 字符 | main、no_total、zero_sections、unk_gt20、flag_b 及其组合 |
| excl_fat（仅 Table S1） | 字符 | main、no_total、zero_sections、unk_gt20、flag_b、total_lt20 及其组合 |

## 6. 完整度、缺失与旗标实测

- 覆盖比 `s21 / TOTAL` 在 304 个有 TOTAL 的国年上：D_GE4 中位 0.9998（Q1 0.9929，Q3 1.0000），≥0.95 占 95.39%，UNK 份额中位 0.01%（Q3 0.71%，最大 16.27%），全部国年 UNK ≤ 20%。FAT 中位 1.0000（Q1 1.0000，Q3 1.0000），≥0.95 占 91.45%，UNK 份额中位 0（Q3 0），最大 31.25%（DK 2024），UNK ≤ 20% 的国年占 99.01%。
- UNK 超过 20% 的 FAT 国年共 3 个：CZ 2018（26 / 123，21.14%）、NO 2022（9 / 31，29.03%）、DK 2024（10 / 32，31.25%）。
- 2024 年：D_GE4 30 个 valid 国年全部入主样本。FAT 30 个 valid 国年中，24 国 TOTAL ≥ 20，其中 DK（TOTAL 32、UNK 10）被 UNK 门槛排除，主样本 23 国。被排除的 7 国为 CY 5、EE 14、IS 5、LU 4、MT 4、SI 13 起（6 国 TOTAL 小于 20）与 DK（UNK 31.25%）。
- b 旗标年主样本一律剔除。2020 年 D_GE4 与 FAT 全部 30 国均带 b 旗标，2020 年主样本为 0 国，年度轨迹图中 2020 年单列或留空，敏感性表另按不剔旗标报告。
- UK 2019 年起无数据，2019–2024 年每年 30 国。2015 年 FAT 有 5 国 TOTAL 小于 20（最小 2 起），2015 与 2024 两端均入 FAT 主样本的国家 23 个。
