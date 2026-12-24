# 门禁核验 · v0.2（round-009 候选 1，Eurostat ESAW 行业构成与严重度梯度）

- 日期：2026-12-24
- 稿件：`Manuscript_draft_v0.2.md`（477 行，摘要 200 词，6 关键词，8 张表，4 条图注，24 条文献，其中 Industrial Health 本刊自引 3 条）
- 依据文件：`阶段2-Eurostat行业/results_stage2.json`（72 项断言）、`results_v02_addendum.json`、`results_employment_denominator.json`（1476 项断言）

## 一、数字对账 check_numbers_v02.py

- 结果：FAILS 0。
- 覆盖：摘要字数与关键词数、引文首现顺序 1 至 24、文献编号 1 至 24 连续、23 号 lfsa_egan2 与 24 号 STROBE、本刊自引 3 条、阶段 2 与增补与就业分母三套断言全过、样本流与 2024 年 30/23 国。
- Table 7 与 Table 8 逐行由 results_employment_denominator.json 生成后比对：2024 D_GE4 六类与 2024 FAT 六类的事故份额、就业份额、超额、区间、代表性比、发生率全部命中，Panel C 合并样本 12 行全部命中，2024 年两套不相似指数与配对代表性比之比命中。
- 2024 年非零国家数、EU-27 定义、Supplementary Table S1 引用、primary outcome 残留 0、pre-specified main comparison 4 处均通过。

## 二、其余机械检查

- writing_check.py 稿件：通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无）。Revision_notes_v0.2.md 与本文同法通过。
- gate_text.py 稿件：FAIL 0 / WARN 0，口径清单 10 条为样本量与分母说明，已人工核对与表内一致。
- writing-gate.py 稿件：PASS，AI 率 59.7（low），无阻断项与警告项，提示项为超长句与单次低频词。

## 三、数据与代码可用性声明

- v0.2 的 DECLARATIONS 已把原「Availability of data and materials」改为两条：`Data availability`（Eurostat ESAW 与 lfsa_egan2 来源、派生数据与 Supplementary Table S1、公开仓库链接待投稿版回填）与 `Code availability`（分析脚本、分析计划与结果文件同仓库）。以上 data availability 与 code availability 声明覆盖 Gate B P0.4 要求，公开仓库链接在投稿版补入。

## 四、质量门禁 paper_quality_gate.py（阶段3-Eurostat行业目录）

- 结论：PASS（100/100）。创新性 40/40，学术性 30/30，论文质量 30/30。
