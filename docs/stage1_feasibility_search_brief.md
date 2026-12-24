# Eurostat ESAW 行业构成与严重度梯度：阶段 1 正式查新与可行性简报（round-009 候选 1）

> 日期：2026-12-24 ｜ 性质：阶段 1 正式查新，承接同日《可行性前置核查简报》
> 数据依据：同目录 `stage1_industry_check.json`、`_cache/hsw_n2_01_NR_all.json`、`_cache/hsw_n2_02_NR_all.json`（只读 Eurostat API，未改稿件、台账或锁）
> 检索工具与时间：paper_search（OpenAlex、Crossref、Europe PMC、PubMed 多源）与网页读取，2026-12-24 下午

## 1. 检索式与覆盖

- 检索式 A：`Eurostat ESAW occupational accidents by economic activity NACE sector distribution fatal non-fatal Europe cross-country`，OpenAlex 与 Crossref 返回 10 条，Europe PMC 与 PubMed 无命中。
- 检索式 B：`fatal non-fatal occupational accidents industry sector share cross-country comparison Europe`，OpenAlex、Crossref、Europe PMC 返回 10 条，PubMed 无命中。
- 检索式 C：`occupational accidents economic activity NACE distribution countries European Union ESAW`，OpenAlex、Crossref、Europe PMC 返回 10 条，PubMed 无命中。
- 检索式 D：`industry sector composition fatal versus non-fatal workplace accidents European countries`，OpenAlex、Crossref、Europe PMC 返回 10 条，PubMed 无命中。
- 官方产品核对：读取 Eurostat Statistics Explained《Accidents at work - statistics by economic activity》正文与数据说明，该页标注 Data extracted in October 2025，Planned update 20 January 2027。

## 2. 检出的邻近文献与官方统计产品

| 来源 | 做了什么 | 与本篇的差别 |
|---|---|---|
| [Accidents at work - statistics by economic activity](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_-_statistics_by_economic_activity)（Eurostat Statistics Explained，2025 年 10 月取数，2023 年数据） | 给 EU 合计口径 2013 至 2023 年 10 个选定 NACE 大类的非致死与致死事故数、发生率与构成份额。2023 年 EU 非致死事故数占比为制造业 18.5%、建筑业 12.9%、批发零售 12.2%、卫生与社会工作 12.1%。致死事故数占比为建筑业 24.0%、运输仓储 16.4%、制造业 13.4%、农林渔 12.9%、批发零售 7.5%、行政支持 6.4%。另给 EU 层面按伤害部位与伤害类型的行业细分 | 只有 EU 合计口径与 10 个选定大类，没有 31 个国家层面的行业构成分布，没有同国致死与非致死配对行业谱差，没有 2015 至 2024 年同国配对变化，也没有全部 21 个一级大类的完整构成 |
| [Analysis of the accidents at work in the European Union](https://doi.org/10.22190/fuwlep2303157r)（Rađenović 2023，Facta Universitatis） | 综述 EU 工伤事故的统计与经济影响，强调确定致死伤害最集中的行业，属 EU 层面概览 | 没有 NACE 一级大类 21 类构成份额的跨国计算，没有国家层面离散度与同国配对差，没有 2015 至 2024 配对变化 |
| [Variation in Eurostat and national statistics of accidents in agriculture](https://doi.org/10.15159/ar.19.190)（Merisalu 等 2019，Agronomy Research） | 比较 Eurostat 与各国农业事故统计的口径差异 | 单行业（农业）统计口径比较，不做全部 NACE 大类构成与严重度配对 |
| [Descriptive analysis and a proposal for a predictive model of fatal occupational accidents in Spain](https://doi.org/10.1016/j.heliyon.2023.e22219)（Fuentes Bargues 等 2023，Heliyon） | 西班牙致死职业事故的描述分析与预测模型 | 单国，非 ESAW 跨国行业构成比较 |
| [Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe](https://doi.org/10.31306/s.62.3.5)（Coelho 2020，Sigurnost） | 用 Eurostat 2014 年数据做社会文化与劳动条件决定因素相关分析 | 分析对象是国家层面的宏观决定因素，不是行业构成份额与严重度梯度 |
| [The impact of occupational accidents on economic Performance: Evidence from the construction](https://doi.org/10.1016/j.ssci.2024.106571)（Estudillo Gil 等 2024，Safety Science） | 建筑业事故对企业经济绩效的影响 | 单行业（建筑业）企业层面，非 31 国全部行业构成 |
| [Working conditions and occupational accidents: focus on indicators of non-standard work arrangements in Belgium and Europe](https://biblio.ugent.be/publication/8538983)（Alali 2017，根特大学学位论文） | 比利时与欧洲非标准用工与工伤关系 | 用工形式主题，非行业构成谱 |
| [Evaluation of occupational accidents in forestry in Europe and Turkey by k-means clustering analysis](https://doi.org/10.3906/tar-2010-55)（Akay 等 2021，Turkish Journal of Agriculture and Forestry） | 23 个 EU 国家与土耳其林业事故指标聚类 | 单行业（林业）聚类，非全部 NACE 行业构成与致死非致死配对 |
| [Work-related head injury and industry sectors in Finland: causes and circumstances](https://doi.org/10.1007/s00420-022-01950-9)（Heimonen 等 2023，IACEH） | 芬兰不同经济部门的工伤性头部损伤原因与情形 | 单国，且聚焦头部损伤原因，不是跨国行业构成 |
| [Fatal Occupational Accidents in Türkiye: A Comparative Analysis with European Countries and an Evaluation of Official and Alternative Data Sources](https://doi.org/10.71445/umbd.1931952)（Ceylan 与 Doğan 2026，Uluborlu Mesleki Bilimler Dergisi） | 土耳其 2016 至 2025 年致死职业事故与 27 个 EU 国家的比较，评估官方与替代数据源 | 国家总体致死事故比较，不是 NACE 行业构成份额与同国配对差 |

## 3. 查新判定

- 直接同题未检出：四组检索式在 OpenAlex、Crossref、Europe PMC 与 PubMed 可返回范围内均未检出 ESAW 行政数据按 NACE 一级大类、31 国、致死与非致死双口径的跨国构成比较论文。
- 官方产品存在邻近内容，但口径不同：Statistics Explained《Accidents at work - statistics by economic activity》只给 EU 合计口径与 10 个选定大类在 2013 至 2023 年的构成与发生率，2023 年 EU 非致死制造业 18.5%、建筑业 12.9%、批发零售 12.2%、卫生与社会工作 12.1%，致死建筑业 24.0%、运输仓储 16.4%、制造业 13.4%、农林渔 12.9%。该页给出 EU 层面的行业发生率与伤害部位、伤害类型的行业细分，但没有 31 国国家层面的行业构成分布，没有国家间离散度，没有同国致死减非致死配对行业谱差，也没有 2015 至 2024 年同国配对变化。本篇须在引言与讨论中正面引用该官方页并写清增量。
- 与在投论文的区分：本流水线在投 14 篇 Industrial Health 稿（IH-2026-0558、0569、0572、0575、0580、0588、0589、0590、0591、0592、0593、0594、0596、0599）与 Fire Safety Journal 1 篇（FISJ-D-26-01296）。其中 0589 用总发生率做跨国趋同，0590 按企业规模做事故份额，0591 按年龄做发生率梯度，0592 用 Phase III deviation 做致死事故情形谱，0593 按缺勤时长分严重度，0594 按 ISCO 职业大类做事故份额，0596 按伤害部位做构成，0599 按接触方式做构成。本篇变量是 NACE Rev. 2 经济活动行业，数据集为 hsw_n2_01 与 hsw_n2_02，与 ISCO 职业分类在分类体系、字段和问题上都不同，与 0596、0599 的结局构成维度也不同。0580 用 ILOSTAT 建筑业致死率相对全行业率之比，数据源与指标均不同。
- 新颖性缺口定位：现有研究要么是单国单行业的行业事故分析，要么是 EU 合计口径的官方描述，缺少 31 个国家 NACE 一级大类构成份额的跨国分布、国家间离散度、同国致死与非致死配对差、2020 年断点约束下的稳健性，以及 2015 至 2024 年同国配对变化。
- 检索缺口如实记录：Semantic Scholar 本轮未跑，Google Scholar 与 arXiv 本轮未跑，PubMed 四组检索式均无命中。写作阶段补检，不在方法中宣称全库穷尽。

## 4. 阶段性结论

GO（有条件）：直接同题未检出，官方统计产品为 EU 合计与 10 个选定大类口径，可在引言中引用并区分。进入阶段 2 建立 `阶段2-Eurostat行业/`，产出数据字典与分析计划，并把前置核查的约束写入分析计划：主分母用 21 个一级大类合计并报告 UNK 份额，TOTAL 分母为敏感性，主样本设 UNK 不超过 20% 且 FAT 侧 TOTAL ≥20 起，2024 年 D_GE4 有效 30 国、FAT 有效 30 国与设门槛后的 24 国并列报告，b 旗标年份（2017、2019、2020、2022、2023）在趋势分析中单列或剔除，主配对用无旗标的 2015 与 2024 两年，补逐国年 Table S1、按国家整群的 bootstrap 区间、以国家为单元的配对检验与主要结局预指定。同时在阶段 3 讨论中处理行业构成与国家就业结构、申报制度、自雇口径等生态混杂。

## 5. 下一步

阶段 2：建 `阶段2-Eurostat行业/`，落数据字典（hsw_n2_01 与 hsw_n2_02 维度、31 国代码、21 个 NACE 大类定义、UNK 与覆盖率口径、b 与 p 旗标定义）与分析计划（主表约 5 至 6 张、图约 4 幅、敏感性清单），复用本轮缓存不再重复拉全量原始数据。
