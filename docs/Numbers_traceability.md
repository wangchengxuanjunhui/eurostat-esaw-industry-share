# 数字可追溯表 · 阶段3-Eurostat行业 Manuscript_draft_v0.1

> 2026-12-24 ｜ 稿件 `Manuscript_draft_v0.1.md` 全部数字来自 `阶段2-Eurostat行业/results_stage2.json`（72 项对账断言全过）与 `industry_panel.csv`，BH q 值由 `check_numbers_v01.py` 从同一 JSON 中的 Wilcoxon p 值按六类检验族（A、C、F、G、H、Q）确定性复算。稿件未引入阶段 2 之外的新数据。

## 1. 样本流与完整度（脚本断言对应 sample_flow / completeness）

| 稿件位置 | 数字 | 来源键 |
|---|---|---|
| 3.1 / Table 1 | 310 网格国年，304 有 TOTAL 且 valid（两严重度） | sample_flow.grid_country_years, ge4_valid, fat_valid |
| 3.1 / Table 1 | D_GE4 主样本 268 国年 31 国、2024 年 30 国 | sample_flow.ge4_main, ge4_main_countries, ge4_main_2024 |
| 3.1 / Table 1 | FAT 主样本 214 国年 28 国、2024 年 23 国，fat_min20 247 国年、2024 年 24 国，FAT 2024 valid 30 国 | sample_flow.fat_main*, fat_min20_*, fat_valid_2024 |
| 3.1 / Table 1 | b 旗标 36 国年（D_GE4 34、FAT 36）：2017 年 2、2019 年 1、2020 年 30、2022 年 1、2023 年 2，p 旗标 EL 2023 | sample_flow.flag_b*, flag_p_list |
| 3.1 / Table 1 | D_GE4 覆盖比中位 0.9998（Q1 0.9929、Q3 1.0000），≥0.95 占 95.39%，UNK 中位 0.01%、最大 16.27% | completeness.D_GE4.* |
| 3.1 / Table 1 | FAT 覆盖比中位 1.0000、≥0.95 占 91.45%，UNK 中位 0、最大 31.25%、≤20% 占 99.01% | completeness.FAT.* |
| 3.1 | UNK>20% 的 3 个 FAT 国年：CZ 2018 21.14%、NO 2022 29.03%、DK 2024 31.25% | 阶段 2 `结果.md` §1 与 industry_panel.csv（DK 2024 unk_share_fat=0.3125） |
| 3.1 / Table 1 | 2024 FAT 30 国计数中位 40、最小 4，<10/<20/<30/<50 = 4/6/11/17 | `check_numbers_v01.py` 从 industry_panel.csv 复算（阶段 2 `结果.md` §1 与 PROGRESS 同） |
| 3.1 | 2024 FAT 排除 7 国：CY 5、EE 14、IS 5、LU 4、MT 4、SI 13（<20）与 DK（UNK 31.25%，TOTAL 32、UNK 10） | excluded_2024.FAT, excluded_counts_2024 |
| 3.2 | 2024 三套 FAT 样本前五：主样本 F 22.56/H 16.00/C 15.40/A 11.39/G 8.00，全 valid F 24.25/H 16.08/C 15.11/A 11.42/G 7.45，fat_min20 F 23.08/H 16.08/C 15.11/A 11.42/G 7.61 | y2024.FAT.main / all_valid / fat_min20 |

## 2. 2024 年 21 类横断面（y2024、bootstrap）

| 稿件位置 | 数字 | 来源键 |
|---|---|---|
| 3.2 / Table 2 Panel A | D_GE4 主样本 21 类中位与 Q1–Q3 全部 21 类 | y2024.D_GE4.main（all_valid 与 main 相同，30 国全入主样本） |
| 3.2 / Table 2 Panel A | FAT 全 valid（30 国）与主样本（23 国）21 类中位与 Q1–Q3 | y2024.FAT.all_valid, y2024.FAT.main |
| 3.2 / Table 2 Panel B | D_GE4 A/C/F/G/H/N/Q 与 FAT A/C/F/G/H/N/Q 的 bootstrap 95% CI | bootstrap.D_GE4.y2024 / bootstrap.FAT.y2024 |
| 3.2 / Table 2 Panel C | 各国最低三与最高三（D_GE4 C/F/G，FAT F/H/A/C） | y2024.*.min_geo/max_geo 与 industry_panel.csv 2024 主样本排序（脚本逐个核对 min/max，前三排序由面板复算一致） |
| 3.2 | 合并主样本：D_GE4 268 国年 C 21.83（14.28–30.94，CI 16.45–25.85）、G 12.09、F 10.79（CI 9.66–12.78）、H 9.28、Q 7.81（CI 6.79–9.33）、N 5.80，FAT 214 国年 F 22.57（17.46–27.01，CI 20.40–24.15）、H 16.94、C 14.76、A 13.71（CI 8.57–15.85）、G 7.78、N 4.03 | pooled_main.*，bootstrap.*.pooled |
| 3.2 注 | 阶段 2 `结果.md` §3 原写 D_GE4 N 6.20%、FAT N 5.00%，经 industry_panel.csv 复算为 5.80% 与 4.03%（6.20% 与 5.00% 实为 2024 年主样本 N 值），本轮已就地更正 `结果.md` 两处转写，数据未改，稿件按 JSON 与面板取值 | industry_panel.csv 复算（check_numbers 已断言） |

## 3. 年度中位与 2015→2024 配对（annual_medians、paired_2015_2024）

| 稿件位置 | 数字 | 来源键 |
|---|---|---|
| 3.3 / Table 3 | D_GE4 每年 n（31/31/29/31/29/0/30/29/28/30）与 C/G/F/H/Q 中位，FAT 每年 n（26/27/23/24/23/0/23/22/23/23）与 F/H/C/A/G 中位 | annual_medians.D_GE4 / FAT 逐年 |
| 3.3 / Table 4A | D_GE4 n=30：C −1.80（Q1 −2.82、Q3 −0.94、CI −2.57–−1.21，4/26，p<0.0001，q<0.0001），Q +1.63（CI 1.14–2.03，24/6，q<0.0001），A −0.54（CI −1.08–−0.21，6/24，p=0.0014，q=0.0028），F −0.27（CI −0.88–0.95，p=0.8612），H +0.25（CI −0.20–0.81，p=0.3185），G +0.22（CI −0.11–1.01，p=0.0978） | paired_2015_2024.D_GE4.* |
| 3.3 / Table 4B | FAT n=23：C −3.30（Q1 −6.34、Q3 −0.68、CI −6.12–−1.91，5/18，p=0.0264，perm 0.0308，sign 0.0106，q=0.158），F +1.67（CI −3.15–3.90，p=0.3011），A +0.56（CI −2.38–3.75，p=0.7151），H +0.22（CI −2.77–1.32，p=0.6051），G −0.16（CI −2.81–0.85，p=0.9032），Q 0.00（CI −0.10–0.97，p=0.3958） | paired_2015_2024.FAT.* |
| 3.3 末 | valid-only FAT 30 对：C −3.77（7/23，p=0.0157）、F +2.61、A +1.60 | paired_2015_2024_valid_only.FAT.* |

## 4. 同国同年 FAT−D_GE4（fat_minus_ge4、fat_minus_ge4_valid_fat_min20）

| 稿件位置 | 数字 | 来源键 |
|---|---|---|
| 3.4 / Table 5A | 合并 214 对 28 国：F +11.19（5.87–16.27，CI 8.19–14.84，191/214）、A +8.53（198/214）、H +7.32（196/214）、G −5.04（22/214）、Q −6.98（3/214）、C −8.22（45/214），国家均值检验 p（C 0.0002，其余 <0.0001），q ≤0.0002 | fat_minus_ge4.pooled.by_cat |
| 3.4 / Table 5B | 2024 年 23 对：F +10.29（5.54–15.58，CI 6.48–15.58，19/23，p=0.0001，q=0.0002，P1），A +7.56（21/23），H +6.42（20/23），G −5.45（2/23），Q −6.94（1/23），C −9.60（5/23） | fat_minus_ge4.y2024.by_cat |
| 3.4 末 | valid+FAT≥20 的 2024 年 24 对与合并 247 对：F +11.10（20/24）/+10.97（222/247），A +8.05/+8.33，H +6.54/+7.38，C −9.39/−7.94，Q −6.98/−7.03 | fat_minus_ge4_valid_fat_min20.y2024 / pooled |

## 5. 敏感性、EU27 与 BH q（sensitivity、eu27_benchmark、脚本复算）

| 稿件位置 | 数字 | 来源键 |
|---|---|---|
| 3.5 / Table 6A | FAT 门槛 0/10/20/30/50/100：合并 n 265/238/214/186/113/73，F 23.03/22.72/22.57/22.57/23.21/22.67，2024 n 29/25/23/18/13/8，F 24.22/23.60/22.56/24.25/24.29/23.91，A 11.39/10.42/11.39/10.90/11.44/16.92 | sensitivity.fat_min_count |
| 3.5 / Table 6B | UNK 门槛 5/10/20/30/50/100：D_GE4 合并 n 256/265/268/268/268/268，C 21.20/21.58/21.83/…，2024 n 28/29/30/…，C 19.69/21.13/21.75/…，FAT 合并 n 196/205/214/216/217/217，F 22.76/22.70/22.57/…，2024 n 23/23/23/23/24/24，F 22.56×4 与 23.08×2 | sensitivity.unk_threshold |
| 3.5 / Table 6C | b 旗标含/剔：D_GE4 304 C 21.49% vs 268 C 21.83%，FAT 244 F 22.53% vs 214 F 22.57%，2024 不变 | sensitivity.flag_b |
| 3.5 / Table 6C | 2020 单列：D_GE4 30 国 C 20.60/G 12.56/F 11.10/H 8.81/Q 8.88，FAT 24 国 F 22.54/H 15.83/C 14.79/A 10.58/G 7.34 | sensitivity.year_2020 |
| 3.5 / Table 6C | TOTAL 分母 2024：D_GE4 C 21.64 vs 21.75、F 11.42 vs 11.65，FAT F 22.50 vs 22.56、H 15.38 vs 16.00，最大差 0.62pp | sensitivity.total_denominator.y2024 |
| 3.5 / Table 6C | EU-27 2024：D_GE4 TOTAL 2,780,969、21 类 2,759,353、UNK 21,616（0.78%），前五 C 18.48/F 12.78/G 12.51/Q 12.35/H 9.34，FAT TOTAL 3,367、21 类 3,330、UNK 36（1.07%），前五 F 23.30/H 16.13/C 13.99/A 12.25/G 8.26，2023 D_GE4 C 18.65/F 13.03，FAT F 24.41/H 16.62 | eu27_benchmark.2024 / 2023 |
| 3.3–3.4、Table 4–5 | BH q：D_GE4 配对 A 0.0028、C<0.0001、Q<0.0001，FAT 配对 C 0.158，2024 FAT−D_GE4 F 0.0002、A<0.0001、H 0.0003、G 0.0005、Q<0.0001、C 0.001，合并 FAT−D_GE4 C 0.0002 其余 <0.0001 | `check_numbers_v01.py` 从同一 JSON 的 Wilcoxon p 值按六类检验族确定性复算（`bh()` 函数）并断言 |

## 6. 脚本校验

- `python check_numbers_v01.py`：FAILS 0。覆盖摘要 184 词（≤200）、72 项阶段 2 断言、样本流、完整度、2024 三样本、极值与 CI、合并样本、配对、FAT−D_GE4、valid+min20 复核、BH q 复算、六档 FAT 门槛与 UNK 门槛、b 旗标、2020、TOTAL 分母、EU27 2023/2024、2024 排除清单、2024 FAT 计数分布、引文首现 1–23、23 条文献编号、Industrial Health 自引 3 条、6 表 4 图注、P1/P2 预指定。
- 与阶段 2 结果 100% 一致，未见稿件引入阶段 2 之外的新数字（BH q 为唯一派生量，算法已写入脚本并可复算）。
