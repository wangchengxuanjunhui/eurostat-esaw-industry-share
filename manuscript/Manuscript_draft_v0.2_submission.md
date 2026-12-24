> **Submission version (v0.2).** Prepared for Industrial Health, 24 December 2026. Unstructured abstract (200 words), 6 keywords, Industrial Health section headings, numeric citations in order of first citation, 8 tables, 4 figure legends, 3 Industrial Health self-citations and supplementary Table S1. Descriptive ecological analysis of published aggregate statistics with country-level paired comparisons; no causal claims.

# Industry composition of non-fatal and fatal occupational accidents in Europe, 2015–2024: a descriptive ecological analysis with an employment-denominator benchmark

**Running title:** INDUSTRY COMPOSITION OF WORK ACCIDENTS

**Authors and affiliations:** Chengxuan WANG1), School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Correspondence:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. Telephone: +86 159 0521 3607; E-mail: 16263597@cumt.edu.cn; ORCID: 0009-0002-9609-2968

---

## Abstract

How recorded occupational injuries are distributed across economic activities in Europe remains poorly described. We analysed Eurostat European Statistics on Accidents at Work data (hsw_n2_01 and hsw_n2_02; NACE Rev. 2) for 31 countries, 2015–2024, and compared industry shares with the employment distribution (Eurostat lfsa_egan2). Shares of 21 NACE sections used the 21-section sum as denominator, restricted to country-years with an unknown section share of at most 20% and without break-in-series flags; fatal accidents also required at least 20 accidents. In 2024, main samples comprised 30 countries for non-fatal accidents (D_GE4) and 23 for fatal accidents (FAT). Median D_GE4 shares were 21.75% for manufacturing, 12.63% for wholesale and retail trade and 11.65% for construction; median FAT shares were 22.56% for construction, 16.00% for transportation and storage and 15.40% for manufacturing. Relative to employment, the FAT construction share was 3.06 times the employment share and the D_GE4 manufacturing share 1.44 times. In the same country-year in 2024, the FAT share exceeded the D_GE4 share by 10.29 percentage points for construction and 7.56 for agriculture, and was 9.60 lower for manufacturing. From 2015 to 2024 the D_GE4 manufacturing share fell by 1.80 percentage points. Industry composition differed markedly by severity and from employment.

**Key words:** Occupational injuries, Accidents at work, Industry, NACE, Severity, Eurostat

---

## 1. INTRODUCTION

Occupational injuries remain a substantial component of the global burden of work-related disease and death. Global estimates for 2019 attributed 2.9 million deaths to work, including 0.32 million from occupational injuries [1]. Information on the economic activity in which injuries are recorded is collected routinely in national notification and insurance systems and is directly relevant to prevention, inspection and compensation, yet comparable cross-country descriptions of the industry composition of recorded occupational accidents are scarce.

National accident statistics in Europe are collected under the European Statistics on Accidents at Work (ESAW) framework, which records non-fatal accidents causing at least four completed calendar days of absence and fatal accidents, and classifies the economic activity of the employer according to NACE Rev. 2 [2-4]. Eurostat publishes aggregate ESAW tables by activity and severity for 31 countries from 2015 onward [2,3]. The official Statistics Explained product on accidents at work by economic activity presents European Union level counts, incidence rates and shares for ten selected NACE sections over 2013–2023 [5]. It reports manufacturing as the leading section among non-fatal accidents and construction among fatal accidents in 2023, but it does not describe the distribution across countries, the dispersion between countries, the contrast between fatal and non-fatal composition within the same country-year, or changes over time at the country level.

Existing evidence on industry and occupational accidents comes from single-country, single-sector or European Union aggregate settings. A review of European Union accident statistics highlighted sectors with concentrated fatal injuries [6]; comparisons of Eurostat and national statistics in agriculture documented differences in recording [7]; descriptive analyses of fatal occupational accidents in Spain proposed a predictive model [8]; and sector-specific studies have addressed head injuries by industry in Finland [9], the economic performance impact of construction accidents [10], the causation of severe and fatal accidents in manufacturing [11], precursors of construction accidents in Spain [12], and forestry accidents through clustering [13]. Comparative work on Türkiye has evaluated official and alternative data sources against European countries [14]. In Industrial Health, national analyses have described non-fatal occupational accidents in Brunei Darussalam [15], occupational injuries among automobile repair workers [16], and risk factors for occupational accidents in agricultural enterprises in Japan [17]. Analyses of ESAW data have also profiled accident characteristics in construction sites [18]. These studies describe single countries, sectors or selected occupational groups, while a cross-country description of the industry composition of recorded fatal and non-fatal accidents across all NACE sections in Europe has not been reported.

Measurement features of ESAW limit direct comparison across countries. The reliability and validity of ESAW variable coding have been questioned [19], under-reporting of non-fatal injuries varies with employment conditions [20], and cross-country differences in accident rates have been related to economic and working conditions [21,22]. The unknown section share and small fatal accident counts in some countries also constrain what composition shares can be calculated.

The present study describes the industry composition of recorded occupational injuries in 31 European countries during 2015–2024 and compares it with the distribution of employment across the same sections. It asked: (i) what share of recorded non-fatal and fatal accidents was attributed to each of the 21 NACE sections in 2024; (ii) how the composition changed between 2015 and 2024 within countries; (iii) whether the fatal and non-fatal industry profiles differed within the same country-year; (iv) how the composition departed from the employment structure; and (v) how the composition was sensitive to completeness thresholds, minimum fatal counts, break-in-series flags and the choice of denominator. The analysis is descriptive and ecological.

---

## 2. SUBJECTS AND METHODS

### 2.1 Data source and indicators

The analysis used published aggregate statistics from Eurostat, the statistical office of the European Union: the dataset `hsw_n2_01` (Non-fatal accidents at work by NACE Rev. 2 activity and sex; DOI 10.2908/HSW_N2_01) and the dataset `hsw_n2_02` (Fatal accidents at work by NACE Rev. 2 activity; DOI 10.2908/HSW_N2_02), both last updated on October 21, 2026 [2,3]. Definitions and recording rules follow the ESAW summary methodology [4]. Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 24, 2026, for 31 two-letter country codes: AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK. Aggregate codes were excluded.

The queries used counts in `unit = NR` and, for `hsw_n2_01`, total sex (`sex = T`); the fatal dataset `hsw_n2_02` has no sex dimension. The activity dimension has 112 codes covering the 21 NACE Rev. 2 sections (A to U), divisions and groups, total (`TOTAL`) and unknown (`UNK`); the analysis was restricted to the 21 sections, `TOTAL` and `UNK`. The sections were agriculture, forestry and fishing (A), mining and quarrying (B), manufacturing (C), electricity, gas, steam and air conditioning supply (D), water supply, sewerage, waste management and remediation activities (E), construction (F), wholesale and retail trade and repair of motor vehicles and motorcycles (G), transportation and storage (H), accommodation and food service activities (I), information and communication (J), financial and insurance activities (K), real estate activities (L), professional, scientific and technical activities (M), administrative and support service activities (N), public administration and defence and compulsory social security (O), education (P), human health and social work activities (Q), arts, entertainment and recreation (R), other service activities (S), activities of households as employers and undifferentiated goods and services (T), and activities of extraterritorial organisations and bodies (U). Two severity categories were analysed: non-fatal accidents with at least four completed calendar days of absence (D_GE4) and fatal accidents (FAT).

Employment denominators were taken from the Eurostat labour force survey table `lfsa_egan2` (Employed persons by economic activity (NACE Rev. 2); DOI 10.2908/LFSA_EGAN2, last updated December 10, 2026) [23], queried with `unit = THS_PER` (thousands of persons), `sex = T`, `age = Y20-64`, the same 31 country codes and the 21 NACE sections, `TOTAL` and `NRP`, for 2015–2024. The country-year sample was unbalanced: all 31 countries contributed in at least one year, whereas the 2024 main samples comprised 30 countries for D_GE4 and 23 for FAT (the United Kingdom had no data from 2019 onward).

For each section $c$ among the 21 sections, the share was calculated with the 21-section sum as the denominator:

$$\text{Share}_{c} = \frac{N_{c}}{\sum_{k=1}^{21} N_{k}}$$

Secondary indicators were the unknown section share (`UNK` divided by `TOTAL`), the coverage ratio (21-section sum divided by `TOTAL`), the residual share (one minus the coverage ratio), the share of each section within the same country-year, and the within-country-year difference between the FAT share and the D_GE4 share for each section.

### 2.2 Sample construction and definitions

A country-year was considered valid for calculating composition shares when its reported total was greater than zero and its 21-section sum was greater than zero. The main sample was restricted to valid country-years with an unknown section share of at most 0.20 and without break-in-series flags (`b`). The main sample for fatal accidents additionally required at least 20 fatal accidents (`TOTAL`) in the country-year. A secondary sample for fatal accidents applied only the minimum count of 20 accidents and did not screen the unknown share or break flags.

2015 was selected as the first year of the series and 2024 as the latest available year; neither year carried a break-in-series flag. Country-years with `b` flags and the year 2020 were reported separately, and alternative thresholds were examined as sensitivity analyses.

### 2.3 Statistical analysis

Composition shares were summarised across countries by the median and quartiles (Q1 and Q3, using the same index-based quartile method throughout), with the number of country-years contributing (n). Annual medians were tabulated for 2015–2024. Countries with qualifying data in both 2015 and 2024 were compared as a paired set, and the median within-country difference, its quartiles and the number of countries with an increase or decrease were reported.

Within-country-year differences between the FAT share and the D_GE4 share were calculated for country-years in which both severity categories met the main-sample criteria, and the median difference, quartiles and the number of country-years with a higher FAT share were reported, pooled and for 2024. Percentile 95% confidence intervals (CIs) for medians and median differences were obtained by a nonparametric bootstrap that resampled countries with replacement within year (2,000 replicates, seed 20261223) for the cross-sectional summaries, and by a country-cluster bootstrap for the pooled paired differences; the same replicates were used for the non-fatal and fatal series.

Paired differences were tested with the Wilcoxon signed-rank test (normal approximation with tie correction), a paired sign-flip permutation test (20,000 permutations) and the sign test, all two-sided. For the pooled FAT minus D_GE4 paired differences, in which a country contributes several country-years, the unit of testing was the country mean. Two main comparisons were specified in the analysis plan before the revision of this report: the 2024 within-country-year FAT minus D_GE4 difference in the construction share (P1), and the 2015 to 2024 within-country change in the non-fatal manufacturing share (P2). These comparisons were not registered in a public trial registry; the analysis plan, including the two main comparisons and the six-section testing family, is available with the analysis code. All other section-level tests were exploratory, and Benjamini–Hochberg q values were calculated within the family of six tested sections (A, C, F, G, H and Q); sections outside this family are presented descriptively without p values. Statistical highlighting in the text rests on P1 and P2.

Sensitivity analyses covered the minimum fatal count threshold (0, 10, 20, 30, 50 and 100 fatal accidents), the unknown section threshold (5%, 10%, 20%, 30%, 50% and 100%), inclusion of all country-years with `b` flags, reporting of 2020 separately, and calculation with total accidents (`TOTAL`) as the denominator. The European Union aggregate for EU-27 member states was computed from the published counts as a benchmark. Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.

### 2.4 Study size, bias and missing data

All country-years with a valid industry distribution were included; no a priori sample size or power calculation was performed. In 2024, the main sample included 30 countries for D_GE4 and 23 countries for FAT. Potential sources of bias include differences between national reporting systems in the recording and classification of economic activity, the proportion of accidents coded as unknown section, break-in-series flags, small fatal accident counts, changes in reporting practice over time, differences in self-employment coverage, and ecological confounding by national employment structure. Missing values were not imputed. The study is reported in line with the STROBE statement [24]. All headline estimates refer to the main sample defined above, and the all-valid and minimum-count-only fatal samples are reported for sensitivity only. The full country-year table of counts and shares for the 21 NACE sections and both severity categories is provided as Supplementary Table S1.

### 2.5 Employment denominator benchmark

To compare the industry composition of accidents with the distribution of the employed population, an employment share was calculated for each section and country-year with the 21-section employment sum as denominator:

$$e_{c} = \frac{E_{c}}{\sum_{k=1}^{21} E_{k}}$$

Four indicators were used. The excess share was the accident share minus the employment share, $\Delta_{c} = s_{c} - e_{c}$, in percentage points. The representation ratio was $R_{c} = s_{c} / e_{c}$, which equals the accident rate in section $c$ divided by the all-section rate. The accident rate per 100,000 employed persons was $r_{c} = 100 \times N_{c} / E_{c}$ with $E_{c}$ in thousands. The dissimilarity index was $D = 0.5 \times \sum_{k=1}^{21} |s_{k} - e_{k}|$, summarising how far the accident distribution departed from the employment structure. Percentile 95% confidence intervals were obtained from the same country-cluster bootstrap (2,000 replicates, seed 20261223). For within-country changes between 2015 and 2024, the change in the accident share was decomposed into the change in the employment share and the change in the excess share, and two-sided sign tests are reported as a descriptive summary without an additional testing family. The employment benchmark is an ecological comparator: the labour force survey is a sample survey restricted to ages 20–64, covers headcounts rather than hours worked or exposure, and small sections missing in some countries were set to zero. Rates per 100,000 employed are therefore reported as relative comparisons only.

---

## 3. RESULTS

### 3.1 Sample coverage and data quality

The country-year matrix contained 31 countries × 10 years = 310 potential country-years. A reported total greater than zero was present in 304 country-years for D_GE4 and in 304 for FAT, and the 21 sections summed to more than zero in all 304 country-years of each severity category, yielding a valid industry composition. The United Kingdom had no data from 2019 onward. For D_GE4, the main sample comprised 268 country-years in 31 countries, with 30 countries in 2024; for FAT, it comprised 214 country-years in 28 countries, with 23 countries in 2024. The FAT sample with only the minimum count of 20 accidents comprised 247 country-years and 24 countries in 2024; the FAT valid sample in 2024 comprised 30 countries.

Table 1 summarises the sample flow and data quality; the full country-year table, with counts, shares, flags and exclusion reasons for all 310 country-years and both severity categories, is provided as Supplementary Table S1. For D_GE4, the coverage ratio (21-section sum divided by `TOTAL`) had a median of 0.9998 (Q1 0.9929; Q3 1.0000) and was at least 0.95 in 95.39% of valid country-years; the unknown section share had a median of 0.01% and a maximum of 16.27%, and all 304 valid country-years were at or below 20%. For FAT, the median coverage ratio was 1.0000 and coverage was at least 0.95 in 91.45% of valid country-years; the unknown section share had a median of 0% and a maximum of 31.25%, and 99.01% of valid country-years were at or below 20%. Three FAT country-years exceeded the 20% unknown threshold: Czechia 2018 (21.14%), Norway 2022 (29.03%) and Denmark 2024 (31.25%).

A break-in-series flag was present in 36 country-years across the two datasets (34 for D_GE4 and 36 for FAT): two countries in 2017 (Germany, France), one in 2019 (Spain), 30 in 2020, one in 2022 (France) and two in 2023 (Greece, Norway). Greece 2023 also carried a `p` flag in D_GE4. Neither 2015 nor 2024 carried any flag. Across the 30 valid countries in 2024, the country-level FAT total had a median of 40 fatal accidents and a minimum of 4; fewer than 10 fatal accidents were recorded in four countries, fewer than 20 in six, fewer than 30 in 11 and fewer than 50 in 17. In 2024, seven valid FAT countries were excluded from the main sample: six because the total was below 20 (Cyprus 5, Estonia 14, Iceland 5, Luxembourg 4, Malta 4 and Slovenia 13) and Denmark because the unknown share was 31.25% (total 32 accidents, 10 unknown). No D_GE4 country was excluded from the 2024 main sample.

### 3.2 Industry composition in 2024

Table 2 shows the 2024 cross-section. In the main sample of 30 countries for D_GE4, the largest median shares were manufacturing (C) at 21.75% (Q1 13.81; Q3 28.72; bootstrap 95% CI 14.86–25.63), wholesale and retail trade (G) at 12.63% (10.58–14.01; CI 11.22–13.82), construction (F) at 11.65% (9.06–14.02; CI 9.34–13.71), transportation and storage (H) at 9.21% (7.93–10.27; CI 8.49–10.05), human health and social work activities (Q) at 8.03% (6.56–10.95; CI 7.56–10.34) and administrative and support service activities (N) at 6.21% (3.86–8.42; CI 4.43–7.60). The remaining sections each accounted for less than 6%: public administration and defence (O) 5.25%, accommodation and food services (I) 3.82%, education (P) 3.12%, agriculture, forestry and fishing (A) 2.79%, water supply and waste management (E) 1.80%, professional and technical activities (M) 1.26%, arts and recreation (R) 1.06%, other services (S) 0.76%, information and communication (J) 0.53%, real estate (L) 0.49%, electricity supply (D) 0.46%, financial and insurance activities (K) 0.33% and mining and quarrying (B) 0.28%; the median share was 0.00% for households as employers (T) and extraterritorial organisations (U), reflecting exact zero values in a majority of countries (the share was non-zero in 16 of 30 countries for T and 15 of 30 for U).

For fatal accidents in 2024 (23 countries), the largest median shares were construction (F) at 22.56% (Q1 16.05; Q3 26.87; bootstrap 95% CI 17.24–26.87), transportation and storage (H) at 16.00% (10.91–22.22; CI 13.92–20.40), manufacturing (C) at 15.40% (12.00–16.36; CI 13.37–16.36), agriculture, forestry and fishing (A) at 11.39% (5.00–17.39; CI 6.45–16.46), wholesale and retail trade (G) at 8.00% (5.20–9.68; CI 5.56–9.26) and administrative and support services (N) at 5.00% (3.75–7.50; CI 3.98–6.90). The remaining sections were water supply and waste management (E) 2.86%, public administration (O) 2.08%, accommodation and food services (I) 1.27%, professional activities (M) 0.97%, human health and social work (Q) 0.97%, education (P) 0.62%, mining (B) 0.56% and electricity supply (D) 0.42%; the median share was 0.00% for information and communication (J), financial activities (K), real estate (L), arts and recreation (R), other services (S), households (T) and extraterritorial organisations (U), reflecting exact zero values in a majority of countries (the share was non-zero in 8, 7, 7, 11, 10, 4 and 0 of 23 countries, respectively, and in 14 of 23 countries for human health and social work).

Country-specific D_GE4 manufacturing shares in 2024 ranged from 9.23% in Luxembourg, 9.33% in Norway and 10.18% in the Netherlands to 34.39% in Hungary, 35.82% in Slovakia and 37.28% in Czechia; construction shares ranged from 4.52% in Slovakia, 4.65% in Hungary and 5.10% in Poland to 19.15% in Austria, 23.70% in Switzerland and 30.26% in Luxembourg; wholesale and retail trade shares ranged from 6.88% in Norway, 7.95% in Sweden and 8.64% in Iceland to 16.75% in Bulgaria, 18.42% in the Netherlands and 26.62% in Greece.

Among the main-sample FAT countries, construction shares ranged from 8.00% in Norway, 11.11% in Finland and 12.00% in the Netherlands to 32.50% in Bulgaria and Portugal and 45.83% in Croatia; transportation and storage shares ranged from 3.45% in Ireland, 4.17% in Croatia and 6.80% in Austria to 28.00% in Latvia, 30.00% in Sweden and 35.48% in Lithuania; agriculture shares ranged from 0.00% in Belgium, 2.94% in France and 4.00% in the Netherlands to 28.00% in Norway, 41.38% in Ireland and 51.46% in Austria; manufacturing shares ranged from 0.00% in Ireland, 2.78% in Finland and 4.85% in Austria to 20.00% in Slovakia, 21.52% in Hungary and 22.50% in Belgium. Among all 30 valid FAT countries, the 2024 medians were 24.25% for construction, 16.08% for transportation and storage, 15.11% for manufacturing, 11.42% for agriculture and 7.45% for wholesale and retail trade; among the 24 valid countries with at least 20 fatal accidents, the corresponding medians were 23.08%, 16.08%, 15.11%, 11.42% and 7.61%. The ordering of the leading sections was unchanged across these three FAT samples (construction, transportation and storage, manufacturing, agriculture, wholesale and retail trade).

### 3.3 Annual medians and paired 2015–2024 comparisons

Table 3 shows the annual median industry composition in the main sample. For D_GE4, the median manufacturing share was 22.31% (n = 31) in 2015, 21.49% in 2016, 20.34% in 2017, 21.75% in 2018, 21.91% in 2019, 22.59% in 2021, 20.81% in 2022, 21.96% in 2023 and 21.75% (n = 30) in 2024; the median wholesale and retail trade share was 12.05% in 2015 and 12.63% in 2024, construction 10.97% and 11.65%, transportation and storage 9.14% and 9.21%, and human health and social work 7.40% and 8.03%. For FAT, the median construction share was 20.41% (n = 26) in 2015 and 22.56% (n = 23) in 2024; transportation and storage was 15.41% and 16.00%, manufacturing 16.13% and 15.40%, agriculture 11.01% and 11.39%, and wholesale and retail trade 7.85% and 8.00%. In 2020, all 30 country-years carried a break-in-series flag, so the main sample retained no country-year for either severity category and the 2020 row is shown for completeness only.

Table 4 shows the paired within-country change between 2015 and 2024. Among the 30 paired countries for D_GE4, the median change was −1.80 percentage points (Q1 −2.82; Q3 −0.94; bootstrap 95% CI −2.57 to −1.21) for manufacturing (C), the pre-specified main comparison P2, with 4 countries increasing and 26 decreasing (Wilcoxon p < 0.0001, permutation p < 0.0001, sign test p = 0.0001, BH q < 0.0001); +1.63 points (Q1 0.81; Q3 2.62; CI 1.14–2.03) for human health and social work (Q) with 24 countries increasing and 6 decreasing (Wilcoxon p < 0.0001, q < 0.0001); and −0.54 points (Q1 −1.31; Q3 −0.11; CI −1.08 to −0.21) for agriculture (A) with 6 increasing and 24 decreasing (Wilcoxon p = 0.0014, q = 0.0028). For construction (F) the median change was −0.27 points (CI −0.88–0.95; 14 increasing, 16 decreasing; p = 0.8612), for transportation and storage (H) +0.25 points (CI −0.20–0.81; p = 0.3185) and for wholesale and retail trade (G) +0.22 points (CI −0.11–1.01; p = 0.0978).

Among the 23 paired countries for FAT, the median change was −3.30 percentage points (Q1 −6.34; Q3 −0.68; bootstrap 95% CI −6.12 to −1.91) for manufacturing (C) with 5 countries increasing and 18 decreasing (Wilcoxon p = 0.0264, permutation p = 0.0308, sign test p = 0.0106; BH q = 0.158), +1.67 points (CI −3.15–3.90; 14 increasing, 9 decreasing; p = 0.3011) for construction (F), +0.56 points (CI −2.38–3.75; p = 0.7151) for agriculture (A), +0.22 points (CI −2.77–1.32; p = 0.6051) for transportation and storage (H), −0.16 points (CI −2.81–0.85; p = 0.9032) for wholesale and retail trade (G) and 0.00 points (CI −0.10–0.97; p = 0.3958) for human health and social work (Q). With the valid FAT sample and the minimum count of 20 accidents (30 paired countries), the manufacturing change was −3.77 points (7 increasing, 23 decreasing; Wilcoxon p = 0.0157), construction +2.61 points and agriculture +1.60 points, consistent in direction with the main paired set.

### 3.4 Fatal versus non-fatal industry profile within country-years

Table 5 shows the within-country-year difference between the FAT share and the D_GE4 share. Across the pooled main sample of 214 paired country-years in 28 countries, the median difference was +11.19 percentage points (Q1 5.87; Q3 16.27; bootstrap 95% CI 8.19–14.84) for construction (F) with a higher FAT share in 191 of 214 pairs, +8.53 points (Q1 3.55; Q3 14.20; CI 5.42–10.91) for agriculture (A) with 198 of 214 pairs, and +7.32 points (Q1 3.89; Q3 12.42; CI 6.11–9.90) for transportation and storage (H) with 196 of 214 pairs. In the opposite direction, the median difference was −5.04 points (Q1 −7.45; Q3 −2.82; CI −6.07 to −4.00) for wholesale and retail trade (G) with 22 of 214 pairs higher, −6.98 points (Q1 −11.40; Q3 −4.90; CI −8.95 to −6.10) for human health and social work (Q) with 3 of 214 pairs higher, and −8.22 points (Q1 −15.87; Q3 −1.92; CI −12.50 to −5.23) for manufacturing (C) with 45 of 214 pairs higher. Country-mean tests for all six sections gave p < 0.0001 for F, A, H, G and Q and p = 0.0002 for C, with all corresponding BH q values at or below 0.0002.

In 2024, 23 paired country-years met the main-sample criteria for both severity categories. The pre-specified main comparison P1, the FAT minus D_GE4 difference in the construction share, was +10.29 percentage points (Q1 5.54; Q3 15.58; bootstrap 95% CI 6.48–15.58), with a higher FAT share in 19 of 23 pairs (Wilcoxon p = 0.0001, permutation p < 0.0001, sign test p = 0.0026, BH q = 0.0002). The direction was the same as in the pooled sample: the FAT share exceeded the D_GE4 share by 7.56 points (CI 4.00–12.38; 21 of 23 pairs; q < 0.0001) for agriculture, by 6.42 points (CI 2.18–10.25; 20 of 23 pairs; q = 0.0003) for transportation and storage, while the FAT share was lower by 5.45 points (CI −6.78 to −3.62; 2 of 23 pairs; q = 0.0005) for wholesale and retail trade, by 6.94 points (CI −8.11 to −6.11; 1 of 23 pairs; q < 0.0001) for human health and social work and by 9.60 points (CI −14.42 to −6.80; 5 of 23 pairs; q = 0.0010) for manufacturing. When the valid FAT sample with the minimum count of 20 accidents was used (24 pairs in 2024; 247 pairs pooled), the corresponding 2024 values were +11.10 points for construction (20 of 24 pairs), +8.05 for agriculture (22 of 24), +6.54 for transportation and storage (21 of 24), −9.39 for manufacturing (5 of 24) and −6.98 for human health and social work (1 of 24).

### 3.5 Sensitivity analyses

Table 6 shows the sensitivity analyses. With a minimum fatal count from 0 to 100 accidents, the pooled FAT median construction share ranged from 22.57% to 23.21% (n from 265 down to 73) and the 2024 median from 22.56% to 24.29% (n from 29 down to 8); construction remained the leading section at every threshold. The 2024 agriculture share rose with the threshold and reached 16.92% at the 100-accident threshold, above the 2024 manufacturing share of 14.39%, while construction and transportation and storage kept their positions.

Across unknown section thresholds from 5% to 100%, the 2024 D_GE4 median manufacturing share ranged from 19.69% to 21.75% and the 2024 FAT median construction share from 22.56% to 23.08%; the pooled D_GE4 median manufacturing share was 21.20% to 21.83% and the pooled FAT median construction share 22.57% to 22.58%. Including all `b`-flagged country-years changed the pooled D_GE4 median manufacturing share from 21.83% (n = 268) to 21.49% (n = 304) and the pooled FAT median construction share from 22.57% (n = 214) to 22.53% (n = 244); the 2024 values were unchanged.

In 2020, reported separately, the median D_GE4 shares were 20.60% for manufacturing, 12.56% for wholesale and retail trade, 11.10% for construction, 8.81% for transportation and storage and 8.88% for human health and social work (30 countries), and the median FAT shares were 22.54% for construction, 15.83% for transportation and storage, 14.79% for manufacturing, 10.58% for agriculture and 7.34% for wholesale and retail trade (24 countries). Using total accidents as the denominator in 2024 reduced the median D_GE4 manufacturing share from 21.75% to 21.64%, the construction share from 11.65% to 11.42%, and the FAT construction share from 22.56% to 22.50% and transportation and storage share from 16.00% to 15.38%; the largest difference between the two denominators was 0.62 percentage points.

For the EU-27 aggregate in 2024 (the aggregate published for the 27 EU member states in the same tables, used as published), the D_GE4 total was 2,780,969 accidents and the 21-section sum 2,759,353, with 21,616 accidents coded as unknown industry (0.78%); the leading shares were manufacturing 18.48%, construction 12.78%, wholesale and retail trade 12.51%, human health and social work 12.35% and transportation and storage 9.34%. The FAT total was 3,367 accidents and the 21-section sum 3,330, with 36 accidents coded as unknown industry (1.07%); the leading shares were construction 23.30%, transportation and storage 16.13%, manufacturing 13.99%, agriculture 12.25% and wholesale and retail trade 8.26%. In 2023, the corresponding EU-27 leading shares were manufacturing 18.65% and construction 13.03% for D_GE4, and construction 24.41% and transportation and storage 16.62% for FAT.

### 3.6 Industry composition relative to employment

The employment denominator was available for all 268 D_GE4 and 214 FAT main-sample country-years, with at least 17 of the 21 sections available in every country-year; the ratio of the 21-section employment sum to the employment total had a median of 0.998. Table 7 shows the comparison for 2024.

In 2024, among the 30 D_GE4 main-sample countries, manufacturing accounted for a median 21.75% of accidents but 12.92% of employment (excess +6.79 percentage points, 95% CI 4.22–9.22; representation ratio 1.44, 95% CI 1.34–1.64), transportation and storage for 9.21% against 5.41% (excess +3.86, CI 2.85–4.61; ratio 1.71, CI 1.57–1.89) and construction for 11.65% against 7.20% (excess +4.66, CI 2.54–6.13; ratio 1.63, CI 1.26–1.91); for wholesale and retail trade (ratio 0.97, CI 0.92–1.03) and human health and social work (ratio 0.96, CI 0.79–1.08) the accident share was close to the employment share. The country-level dissimilarity index had a median of 0.258 (95% CI 0.241–0.268).

Among the 23 FAT main-sample countries, construction accounted for a median 22.56% of fatal accidents against 7.14% of employment (excess +15.72 percentage points, CI 10.94–18.72; ratio 3.06, CI 2.39–3.54), transportation and storage for 16.00% against 5.61% (excess +10.97, CI 7.10–14.79; ratio 3.11, CI 2.19–3.55) and agriculture, forestry and fishing for 11.39% against 2.76% (excess +6.70, CI 2.37–13.16; ratio 2.75, CI 1.63–4.99), whereas manufacturing (ratio 0.90, CI 0.79–1.16), wholesale and retail trade (0.53, CI 0.43–0.75) and human health and social work (0.11, CI 0.00–0.21) had fatal shares at or below their employment shares. The median dissimilarity index was 0.479 (CI 0.456–0.501). Within the same 23 country-years in 2024, the FAT-to-D_GE4 ratio of representation ratios was 2.14 for construction, 3.66 for agriculture and 1.72 for transportation and storage, and 0.59, 0.55 and 0.14 for manufacturing, wholesale and retail trade and human health and social work, respectively; the paired dissimilarity index was 0.479 for FAT and 0.249 for D_GE4, a difference of 0.210.

Over the pooled main sample the same ordering held (Table 7, pooled columns): for D_GE4, manufacturing accounted for 21.83% of accidents against 13.21% of employment (excess +7.14, CI 4.85–10.14; ratio 1.48, CI 1.33–1.66) and construction for 10.79% against 7.00% (excess +4.41, CI 2.34–5.54; ratio 1.66, CI 1.34–1.86); for FAT, construction accounted for 22.57% against 6.97% (excess +15.51, CI 13.03–17.00; ratio 3.06, CI 2.74–3.49) and transportation and storage for 16.94% against 5.33% (excess +11.24, CI 9.38–14.50; ratio 3.09, CI 2.70–3.55). Between 2015 and 2024 (Table 8), the median change in the D_GE4 manufacturing share (−1.80 percentage points, CI −2.57 to −1.21) was accompanied by a median change in the employment share of −0.88 points, leaving a change in the excess share of −0.97 points (95% CI −1.74 to −0.50; sign test p = 0.0428). For wholesale and retail trade the accident share rose by 0.22 points while the employment share fell by 1.04 points, an excess change of +1.25 points (CI 0.86–2.01; p = 0.0014); for human health and social work the excess share rose by 0.74 points (CI 0.23–1.95; p = 0.0161) and for agriculture by 0.32 points (CI 0.10–0.93; p = 0.0428). For FAT, the manufacturing excess share fell by 3.25 points (CI −5.43 to −0.53; p = 0.0931) and no other section reached a two-sided p below 0.05.

---

## 4. DISCUSSION

This descriptive ecological analysis of Eurostat ESAW data for 31 European countries found that the industry composition of recorded occupational injuries differed markedly by severity. In 2024, non-fatal accidents were concentrated in manufacturing (median 21.75% of the 21-section total), wholesale and retail trade (12.63%) and construction (11.65%). Fatal accidents were concentrated in construction (22.56%), transportation and storage (16.00%) and manufacturing (15.40%). Within the same country-year, the fatal profile exceeded the non-fatal profile by about 10 percentage points for construction and about 8 points for agriculture, and was about 10 points lower for manufacturing. Between 2015 and 2024 the non-fatal manufacturing share fell by 1.80 percentage points in 26 of 30 paired countries, while the human health and social work share rose by 1.63 points in 24 of 30 paired countries. Relative to the employment structure, construction, transportation and storage and agriculture were most over-represented among fatal accidents (2024 representation ratios 3.06, 3.11 and 2.75), and manufacturing, transportation and storage and construction among non-fatal accidents (1.44, 1.71 and 1.63).

The official EU-27 description for 2023 likewise reported manufacturing as the leading section among non-fatal accidents and construction among fatal accidents [5]; our EU-27 aggregate for 2024 gave 18.48% for manufacturing among non-fatal accidents and 23.30% for construction among fatal accidents, with the same ordering of the leading sections. The present analysis extends that product by quantifying the country-level distribution and its dispersion, by describing changes between 2015 and 2024, and by pairing fatal and non-fatal composition within the same country-year. The aggregate and the country median differ in level: for the 2024 D_GE4, human health and social work was 12.35% in the EU-27 aggregate but 8.03% in the unweighted country median, while manufacturing was 18.48% in the aggregate and 21.75% in the country median. These differences reflect the weighting of large countries in the aggregate and the countries contributing in each year.

The comparison with single-country and sector studies is consistent with the overall pattern. Sector-specific analyses of construction [10,12,18], manufacturing [11], agriculture [7,17], forestry [13] and head injuries in Finland [9] document that the injury burden and its circumstances are concentrated in particular sectors and differ in profile. National analyses of non-fatal and fatal accidents [8,14-16] report sector-specific counts and characteristics within single countries. The present analysis differs in using administrative ESAW data and in describing the internal composition of recorded accidents across 31 countries and all 21 NACE sections rather than the risk per worker or the mechanisms of injury.

The contrast between the fatal and non-fatal industry profiles is large and consistent. Construction, agriculture and transportation and storage had higher shares among fatal than among non-fatal accidents in more than 190 of 214 paired country-years, while manufacturing, human health and social work and wholesale and retail trade had lower shares in most pairs. This contrast is a difference in case composition. Because these shares are proportions of recorded accidents, they describe how the mix of economic activities differs between accidents of different severity. The employment benchmark showed that the fatal profile also departed more strongly from the employment structure than the non-fatal profile (dissimilarity index 0.479 vs 0.249 in 2024), in the same direction: construction, transportation and storage and agriculture were over-represented among fatal accidents relative to employment. The consistency of the pattern across countries and years indicates that it is a robust feature of the recorded data rather than a result of particular thresholds.

The change in the non-fatal composition between 2015 and 2024 was modest in size and concentrated in manufacturing and human health and social work: the manufacturing share decreased in 26 of 30 paired countries and the human health and social work share increased in 24 of 30. For fatal accidents, manufacturing decreased in 18 of 23 paired countries, but the confidence interval of that change was wide and the q value did not reach the exploratory threshold; no trend is claimed for the other fatal sections. Between 2015 and 2024 the non-fatal manufacturing share fell by 1.80 percentage points, of which about half (−0.88 points) corresponded to a parallel decline in the employment share, leaving an excess-share change of −0.97 points; for human health and social work, wholesale and retail trade and agriculture the accident share rose relative to employment. Several explanations are possible and cannot be distinguished with these data. Changes in reporting and coding practice, changes in the industry and employment composition of the covered economy, and genuine changes in the distribution of non-fatal injuries could each produce a shift of this size. The reliability and validity of ESAW variable coding have been questioned [19], under-reporting of non-fatal injuries varies with employment conditions [20], and cross-country differences in accident rates have been linked to economic and working conditions [21,22]. The comparison spans the 2020 break-in-series year, when all country-years were flagged and excluded from the main sample, so the endpoint change should be read as an aggregate description across that break rather than as a continuous trend. The change should therefore be read as a change in the recorded composition rather than as evidence of a change in injury risk.

Coverage of the industry variable was high in both severity categories. The median D_GE4 coverage ratio was 0.9998 and the unknown share 0.01%, yet three FAT country-years had an unknown share above 20% and seven valid FAT countries were excluded from the 2024 main sample, six of them because fewer than 20 fatal accidents were recorded. The country-level FAT total in 2024 had a median of 40 and was below 20 in six countries, so the fatal composition in those countries is based on small numbers. With a minimum fatal count from 0 to 100, the 2024 median construction share ranged from 22.56% to 24.29% and the direction of the composition was unchanged. Using total accidents as denominator rather than the 21-section sum changed the leading shares by at most 0.62 percentage points, because the unknown share was small in both severity categories.

Several aspects of measurement limit what can be concluded. First, industry codes reflect the employer's registered activity and national recording practice, and the unknown section was not imputed. Second, a break-in-series flag was present in 36 country-years, mainly in 2020, and those country-years were excluded from the main sample and reported separately. Third, the fatal dataset has no sex dimension and the non-fatal table was queried at total sex, so the composition cannot be described by sex or age. Fourth, the accident counts and the employment denominator come from different sources: the labour force survey is a sample survey restricted to ages 20–64 and measures headcounts, not hours or exposure, so the employment share is an ecological comparator rather than a denominator for individual risk. Fifth, the data are published annual aggregates with a small number of qualifying countries in some years, including none in 2020 after the break-flag exclusion and 23 countries for FAT in 2024. Sixth, the fatal and non-fatal definitions refer to deaths within one year and at least four completed calendar days of absence, respectively, so the two severity categories are not interchangeable measures of severity.

### Limitations

This is an ecological analysis of published aggregate statistics and cannot estimate individual-level risk, occupational exposure or causal effects of national policies. The industry classification is limited to 21 NACE sections, the non-fatal table was analysed at total sex, and no age dimension is available. Coverage of the industry variable was incomplete in a minority of country-years, the main analysis excluded country-years with an unknown share above 20% and those with break-in-series flags, and the fatal analysis required at least 20 fatal accidents. No information on reporting-system quality, self-employment coverage or injury mechanism was included. The employment benchmark (Eurostat lfsa_egan2) covered ages 20–64, measured headcounts rather than hours worked or exposure, and was unavailable for some small sections, so excess shares and representation ratios are relative comparisons and do not estimate individual risk. The 2015 to 2024 comparison spans the 2020 break-in-series year. The two main comparisons were specified in the analysis plan and the study was not pre-registered. STROBE reporting was followed where applicable [24].

### Conclusions

Across 31 European countries in 2015–2024, recorded non-fatal occupational injuries were concentrated in manufacturing, wholesale and retail trade and construction, whereas fatal accidents were concentrated in construction, transportation and storage and manufacturing; relative to employment, construction, transportation and storage and agriculture were most over-represented among fatal accidents. Within the same country-year, the fatal industry profile differed markedly from the non-fatal profile in the same directions across countries and years, and the non-fatal manufacturing share fell while the human health and social work share rose between 2015 and 2024. The share estimates rest on the reported unknown share, minimum counts and break-in-series flags, which are reported alongside each estimate.

---

## DECLARATIONS

- **Ethics approval and consent to participate:** Not applicable. This study analysed publicly available aggregate country-year statistics from the Eurostat European Statistics on Accidents at Work (ESAW) database (indicators hsw_n2_01 and hsw_n2_02); no individual-level records were accessed or linked, and no human participants were involved.
- **Consent for publication:** Not applicable (no individual-level data).
- **Data availability:** Eurostat ESAW tables hsw_n2_01 (DOI 10.2908/HSW_N2_01; last updated October 21, 2026) and hsw_n2_02 (DOI 10.2908/HSW_N2_02; last updated October 21, 2026) and the employment table lfsa_egan2 (DOI 10.2908/LFSA_EGAN2; last updated December 10, 2026) are publicly available from https://ec.europa.eu/eurostat/databrowser/ (accessed December 24, 2026). Analysis scripts, derived country-year datasets (including the full country-year table, Supplementary Table S1), results, figure-generation code and the exact Eurostat API query definitions (docs/api_queries.md) are publicly available at https://github.com/wangchengxuanjunhui/eurostat-esaw-industry-share. No individual-level data were used.
- **Code availability:** Analysis scripts, the analysis plan, result files and figure-generation code are publicly available at https://github.com/wangchengxuanjunhui/eurostat-esaw-industry-share.
- **Competing interests:** The author declares no competing interests.
- **Funding:** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.
- **Authors' contributions:** C.W. designed the study, acquired and analysed the data, drafted the manuscript and approved the final version.
- **Acknowledgements:** None.
- **Use of artificial intelligence or AI-assisted technologies:** An AI-based assistant was used for language editing and for drafting parts of the analysis code. All estimates were checked and verified by the author, who takes responsibility for the content.
- **Reporting guideline:** The study is reported in line with the STROBE statement [24]; the completed STROBE checklist is provided as supplementary information.

---

## Tables

### Table 1. Sample construction, completeness of the industry variable and data quality, Eurostat ESAW hsw_n2_01 and hsw_n2_02, 31 countries, 2015–2024

| Item | Value |
|---|---|
| Potential country-years (31 countries × 10 years) | 310 |
| D_GE4 country-years with total count reported | 304 |
| Valid D_GE4 country-years (21 NACE sections sum > 0) | 304 |
| Main D_GE4 country-years (unknown share ≤ 0.20, no break flag) | 268 (31 countries; 2024: 30 countries) |
| FAT country-years with total count reported | 304 |
| Valid FAT country-years (21 NACE sections sum > 0) | 304 |
| Main FAT country-years (unknown share ≤ 0.20, no break flag, ≥ 20 fatal accidents) | 214 (28 countries; 2024: 23 countries) |
| FAT country-years with only ≥ 20 fatal accidents | 247 (2024: 24 countries) |
| D_GE4 coverage ratio (21-section sum / total), median (Q1–Q3) | 0.9998 (0.9929–1.0000) |
| D_GE4 coverage ratio ≥ 0.95 | 95.39% |
| FAT coverage ratio (21-section sum / total), median (Q1–Q3) | 1.0000 (1.0000–1.0000) |
| FAT coverage ratio ≥ 0.95 | 91.45% |
| Unknown section share, D_GE4 median (maximum); country-years ≤ 20% | 0.01% (16.27%); 100% |
| Unknown section share, FAT median (maximum); country-years ≤ 20% | 0% (31.25%); 99.01% |
| Country-years with break-in-series flag (b) | 36 (2017: 2; 2019: 1; 2020: 30; 2022: 1; 2023: 2) |
| 2024 FAT count across 30 valid countries, median (minimum) | 40 (4) fatal accidents |
| 2024 countries with FAT count <10 / <20 / <30 / <50 | 4 / 6 / 11 / 17 |
| 2024 main sample | D_GE4 30 countries; FAT 23 countries |

Coverage ratio = 21-section sum divided by the severity-specific total count. Valid country-years = total count reported and 21-section sum > 0. Main sample excludes country-years with an unknown section share above 20% and country-years with a break-in-series flag; the FAT main sample also requires at least 20 fatal accidents. The UK had no data from 2019 onward.

### Table 2. Industry composition in 2024, all valid countries and main sample

**Panel A. Median (Q1–Q3) share of the 21 NACE sections**

| NACE section | D_GE4 all valid (n = 30) | D_GE4 main (n = 30) | FAT all valid (n = 30) | FAT main (n = 23) |
|---|---|---|---|---|
| A Agriculture, forestry and fishing | 2.79% (1.73–4.36) | 2.79% (1.73–4.36) | 11.42% (5.00–17.55) | 11.39% (5.00–17.39) |
| B Mining and quarrying | 0.28% (0.19–0.69) | 0.28% (0.19–0.69) | 0.00% (0.00–0.97) | 0.56% (0.00–1.85) |
| C Manufacturing | 21.75% (13.81–28.72) | 21.75% (13.81–28.72) | 15.11% (7.69–18.57) | 15.40% (12.00–16.36) |
| D Electricity, gas, steam and air conditioning supply | 0.46% (0.22–0.78) | 0.46% (0.22–0.78) | 0.00% (0.00–1.23) | 0.42% (0.00–1.43) |
| E Water supply; sewerage, waste management and remediation | 1.80% (1.30–3.20) | 1.80% (1.30–3.20) | 2.25% (0.00–3.70) | 2.86% (1.11–4.97) |
| F Construction | 11.65% (9.06–14.02) | 11.65% (9.06–14.02) | 24.25% (17.24–28.57) | 22.56% (16.05–26.87) |
| G Wholesale and retail trade; repair of motor vehicles | 12.63% (10.58–14.01) | 12.63% (10.58–14.01) | 7.45% (5.00–9.68) | 8.00% (5.20–9.68) |
| H Transportation and storage | 9.21% (7.93–10.27) | 9.21% (7.93–10.27) | 16.08% (10.91–20.40) | 16.00% (10.91–22.22) |
| I Accommodation and food service activities | 3.82% (2.73–5.78) | 3.82% (2.73–5.78) | 0.86% (0.00–3.38) | 1.27% (0.00–3.45) |
| J Information and communication | 0.53% (0.40–0.67) | 0.53% (0.40–0.67) | 0.00% (0.00–0.28) | 0.00% (0.00–0.40) |
| K Financial and insurance activities | 0.33% (0.22–0.51) | 0.33% (0.22–0.51) | 0.00% (0.00–0.00) | 0.00% (0.00–0.28) |
| L Real estate activities | 0.49% (0.29–0.62) | 0.49% (0.29–0.62) | 0.00% (0.00–0.00) | 0.00% (0.00–0.28) |
| M Professional, scientific and technical activities | 1.26% (0.96–1.75) | 1.26% (0.96–1.75) | 0.52% (0.00–1.43) | 0.97% (0.00–1.85) |
| N Administrative and support service activities | 6.21% (3.86–8.42) | 6.21% (3.86–8.42) | 4.14% (0.00–6.41) | 5.00% (3.75–7.50) |
| O Public administration and defence; compulsory social security | 5.25% (3.68–7.94) | 5.25% (3.68–7.94) | 1.91% (0.00–4.00) | 2.08% (1.27–4.00) |
| P Education | 3.12% (1.53–4.47) | 3.12% (1.53–4.47) | 0.00% (0.00–0.83) | 0.62% (0.00–0.86) |
| Q Human health and social work activities | 8.03% (6.56–10.95) | 8.03% (6.56–10.95) | 0.31% (0.00–2.00) | 0.97% (0.00–2.08) |
| R Arts, entertainment and recreation | 1.06% (0.87–1.55) | 1.06% (0.87–1.55) | 0.00% (0.00–0.62) | 0.00% (0.00–1.35) |
| S Other service activities | 0.76% (0.58–1.10) | 0.76% (0.58–1.10) | 0.00% (0.00–0.56) | 0.00% (0.00–0.97) |
| T Activities of households as employers | 0.00% (0.00–0.03) | 0.00% (0.00–0.03) | 0.00% (0.00–0.00) | 0.00% (0.00–0.00) |
| U Activities of extraterritorial organisations and bodies | 0.00% (0.00–0.01) | 0.00% (0.00–0.01) | 0.00% (0.00–0.00) | 0.00% (0.00–0.00) |

**Panel B. Bootstrap 95% confidence intervals for selected main-sample medians, 2024**

| NACE section | D_GE4 main (n = 30) | FAT main (n = 23) |
|---|---|---|
| A Agriculture, forestry and fishing | 2.12–3.49 | 6.45–16.46 |
| C Manufacturing | 14.86–25.63 | 13.37–16.36 |
| F Construction | 9.34–13.71 | 17.24–26.87 |
| G Wholesale and retail trade | 11.22–13.82 | 5.56–9.26 |
| H Transportation and storage | 8.49–10.05 | 13.92–20.40 |
| N Administrative and support services | 4.43–7.60 | 3.98–6.90 |
| Q Human health and social work | 7.56–10.34 | 0.00–2.00 |

**Panel C. Country-specific extremes in the 2024 main sample**

| Section and sample | Lowest three countries | Highest three countries |
|---|---|---|
| D_GE4 manufacturing (30 countries) | LU 9.23%, NO 9.33%, NL 10.18% | HU 34.39%, SK 35.82%, CZ 37.28% |
| D_GE4 construction (30 countries) | SK 4.52%, HU 4.65%, PL 5.10% | AT 19.15%, CH 23.70%, LU 30.26% |
| D_GE4 wholesale and retail trade (30 countries) | NO 6.88%, SE 7.95%, IS 8.64% | BG 16.75%, NL 18.42%, EL 26.62% |
| FAT construction (23 countries) | NO 8.00%, FI 11.11%, NL 12.00% | PT 32.50%, BG 32.50%, HR 45.83% |
| FAT transportation and storage (23 countries) | IE 3.45%, HR 4.17%, AT 6.80% | LV 28.00%, SE 30.00%, LT 35.48% |
| FAT agriculture (23 countries) | BE 0.00%, FR 2.94%, NL 4.00% | NO 28.00%, IE 41.38%, AT 51.46% |
| FAT manufacturing (23 countries) | IE 0.00%, FI 2.78%, AT 4.85% | SK 20.00%, HU 21.52%, BE 22.50% |

Shares are proportions of the 21-section sum and are not per-worker risks. Panel A quartiles are index-based. Panel B gives percentile bootstrap 95% confidence intervals based on 2,000 country-level replicates. Panel C extremes are illustrative; the full country-year table is provided as Supplementary Table S1. A median of 0.00% indicates an exact zero median; the share was non-zero in 16 of 30 (T) and 15 of 30 (U) D_GE4 countries, and in 8, 7, 7, 11, 10, 4 and 0 of 23 FAT countries for J, K, L, R, S, T and U, respectively.

### Table 3. Annual median industry shares in the main sample, 2015–2024

| Year | D_GE4 countries, n | D_GE4 C | G | F | H | Q | FAT countries, n | FAT F | H | C | A | G |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 31 | 22.31% | 12.05% | 10.97% | 9.14% | 7.40% | 26 | 20.41% | 15.41% | 16.13% | 11.01% | 7.85% |
| 2016 | 31 | 21.49% | 12.31% | 10.69% | 8.81% | 7.40% | 27 | 21.40% | 16.95% | 14.92% | 15.20% | 7.81% |
| 2017 | 29 | 20.34% | 11.63% | 10.69% | 9.51% | 6.92% | 23 | 21.48% | 20.34% | 14.52% | 15.00% | 6.45% |
| 2018 | 31 | 21.75% | 11.91% | 10.45% | 9.78% | 6.95% | 24 | 21.18% | 18.03% | 15.40% | 14.08% | 6.15% |
| 2019 | 29 | 21.91% | 11.98% | 10.74% | 9.81% | 7.13% | 23 | 24.14% | 14.67% | 14.70% | 9.52% | 6.98% |
| 2020 | 0 | — | — | — | — | — | 0 | — | — | — | — | — |
| 2021 | 30 | 22.59% | 12.66% | 10.64% | 9.11% | 8.49% | 23 | 23.25% | 16.82% | 15.21% | 9.63% | 8.74% |
| 2022 | 29 | 20.81% | 11.84% | 10.70% | 8.92% | 8.40% | 22 | 23.21% | 15.82% | 15.00% | 15.25% | 7.61% |
| 2023 | 28 | 21.96% | 12.28% | 11.76% | 9.01% | 7.93% | 23 | 26.92% | 18.52% | 13.04% | 13.95% | 7.14% |
| 2024 | 30 | 21.75% | 12.63% | 11.65% | 9.21% | 8.03% | 23 | 22.56% | 16.00% | 15.40% | 11.39% | 8.00% |

Main sample: valid country-year, unknown section share ≤ 0.20 and no break-in-series flag; FAT additionally requires at least 20 fatal accidents. C manufacturing; F construction; G wholesale and retail trade; H transportation and storage; Q human health and social work; A agriculture, forestry and fishing. In 2020, all 30 country-years carried a break-in-series flag, so the main sample retained no country-year for either severity category; the 2020 medians reported separately (without the break-flag exclusion) were 20.60% (C) for D_GE4 (30 countries) and 22.54% (F) for FAT (24 countries).

### Table 4. Paired within-country change in industry share between 2015 and 2024, main sample

**Panel A. Non-fatal accidents (D_GE4), 30 paired countries**

| NACE section | Median change (percentage points) | Q1–Q3 | Bootstrap 95% CI | Countries up / down | Wilcoxon p | BH q |
|---|---|---|---|---|---|---|
| C Manufacturing (P2) | −1.80 | −2.82 to −0.94 | −2.57 to −1.21 | 4 / 26 | <0.0001 | <0.0001 |
| Q Human health and social work | +1.63 | 0.81–2.62 | 1.14–2.03 | 24 / 6 | <0.0001 | <0.0001 |
| A Agriculture, forestry and fishing | −0.54 | −1.31 to −0.11 | −1.08 to −0.21 | 6 / 24 | 0.0014 | 0.0028 |
| F Construction | −0.27 | −1.68–1.52 | −0.88–0.95 | 14 / 16 | 0.8612 | — |
| H Transportation and storage | +0.25 | −0.63–0.94 | −0.20–0.81 | 17 / 13 | 0.3185 | — |
| G Wholesale and retail trade | +0.22 | −0.42–1.15 | −0.11–1.01 | 17 / 13 | 0.0978 | — |
| O Public administration and defence | −0.30 | −1.76–0.75 | — | 12 / 18 | — | — |
| N Administrative and support services | +0.49 | −0.57–1.07 | — | 18 / 12 | — | — |

**Panel B. Fatal accidents (FAT), 23 paired countries**

| NACE section | Median change (percentage points) | Q1–Q3 | Bootstrap 95% CI | Countries up / down | Wilcoxon p | BH q |
|---|---|---|---|---|---|---|
| C Manufacturing | −3.30 | −6.34 to −0.68 | −6.12 to −1.91 | 5 / 18 | 0.0264 | 0.158 |
| F Construction | +1.67 | −3.17–3.94 | −3.15–3.90 | 14 / 9 | 0.3011 | — |
| A Agriculture, forestry and fishing | +0.56 | −2.44–4.00 | −2.38–3.75 | 13 / 10 | 0.7151 | — |
| H Transportation and storage | +0.22 | −5.89–1.79 | −2.77–1.32 | 12 / 11 | 0.6051 | — |
| G Wholesale and retail trade | −0.16 | −3.08–2.64 | −2.81–0.85 | 11 / 12 | 0.9032 | — |
| Q Human health and social work | 0.00 | −0.45–0.97 | −0.10–0.97 | 10 / 8 | 0.3958 | — |

Change = share in 2024 minus share in 2015 within the same country; positive values indicate an increase. Paired countries meet the main-sample criteria in both years. BH q values are given for section-level tests with q below 0.10. P2 is the pre-specified main comparison (D_GE4 manufacturing change). Rows for O and N in Panel A are descriptive only and were outside the six-section testing family.

### Table 5. Within-country-year difference between fatal and non-fatal industry shares, main sample

**Panel A. Pooled main sample, 214 paired country-years in 28 countries**

| NACE section | Median difference (FAT − D_GE4), percentage points | Q1–Q3 | Bootstrap 95% CI | Pairs with higher FAT share | Country-mean Wilcoxon p | BH q |
|---|---|---|---|---|---|---|
| F Construction | +11.19 | 5.87–16.27 | 8.19–14.84 | 191 / 214 | <0.0001 | <0.0001 |
| A Agriculture, forestry and fishing | +8.53 | 3.55–14.20 | 5.42–10.91 | 198 / 214 | <0.0001 | <0.0001 |
| H Transportation and storage | +7.32 | 3.89–12.42 | 6.11–9.90 | 196 / 214 | <0.0001 | <0.0001 |
| G Wholesale and retail trade | −5.04 | −7.45 to −2.82 | −6.07 to −4.00 | 22 / 214 | <0.0001 | <0.0001 |
| Q Human health and social work | −6.98 | −11.40 to −4.90 | −8.95 to −6.10 | 3 / 214 | <0.0001 | <0.0001 |
| C Manufacturing | −8.22 | −15.87 to −1.92 | −12.50 to −5.23 | 45 / 214 | 0.0002 | 0.0002 |

**Panel B. 2024, 23 paired country-years**

| NACE section | Median difference (FAT − D_GE4), percentage points | Q1–Q3 | Bootstrap 95% CI | Pairs with higher FAT share | Wilcoxon p | BH q |
|---|---|---|---|---|---|---|
| F Construction (P1) | +10.29 | 5.54–15.58 | 6.48–15.58 | 19 / 23 | 0.0001 | 0.0002 |
| A Agriculture, forestry and fishing | +7.56 | 3.55–12.75 | 4.00–12.38 | 21 / 23 | <0.0001 | <0.0001 |
| H Transportation and storage | +6.42 | 1.03–12.81 | 2.18–10.25 | 20 / 23 | 0.0002 | 0.0003 |
| G Wholesale and retail trade | −5.45 | −7.02 to −2.54 | −6.78 to −3.62 | 2 / 23 | 0.0004 | 0.0005 |
| Q Human health and social work | −6.94 | −9.20 to −6.11 | −8.11 to −6.11 | 1 / 23 | <0.0001 | <0.0001 |
| C Manufacturing | −9.60 | −15.82 to −6.00 | −14.42 to −6.80 | 5 / 23 | 0.0010 | 0.0010 |

Pairs require both D_GE4 and FAT to meet the main-sample criteria in the same country-year (D_GE4: valid, unknown share ≤ 0.20, no break flag; FAT: the same plus ≥ 20 fatal accidents). A positive difference indicates a higher share among fatal accidents. P1 is the pre-specified main comparison (2024 FAT minus D_GE4 construction difference). For the pooled panel, p values are based on country means (n = 28).

### Table 6. Sensitivity analyses

**Panel A. Minimum fatal accident count, 2024 and pooled main sample**

| Minimum fatal accidents | Pooled country-years, n | Pooled FAT F median | Pooled FAT H median | 2024 countries, n | 2024 FAT F median | 2024 FAT A median |
|---|---|---|---|---|---|---|
| 0 | 265 | 23.03% | 16.67% | 29 | 24.22% | 11.39% |
| 10 | 238 | 22.72% | 17.65% | 25 | 23.60% | 10.42% |
| 20 | 214 | 22.57% | 16.94% | 23 | 22.56% | 11.39% |
| 30 | 186 | 22.57% | 16.87% | 18 | 24.25% | 10.90% |
| 50 | 113 | 23.21% | 16.11% | 13 | 24.29% | 11.44% |
| 100 | 73 | 22.67% | 15.56% | 8 | 23.91% | 16.92% |

**Panel B. Unknown section threshold**

| Unknown share threshold | D_GE4 pooled country-years, n | D_GE4 pooled C median | D_GE4 2024 countries, n | D_GE4 2024 C median | FAT pooled country-years, n | FAT pooled F median | FAT 2024 countries, n | FAT 2024 F median |
|---|---|---|---|---|---|---|---|---|
| ≤ 5% | 256 | 21.20% | 28 | 19.69% | 196 | 22.76% | 23 | 22.56% |
| ≤ 10% | 265 | 21.58% | 29 | 21.13% | 205 | 22.70% | 23 | 22.56% |
| ≤ 20% (main) | 268 | 21.83% | 30 | 21.75% | 214 | 22.57% | 23 | 22.56% |
| ≤ 30% | 268 | 21.83% | 30 | 21.75% | 216 | 22.57% | 23 | 22.56% |
| ≤ 50% | 268 | 21.83% | 30 | 21.75% | 217 | 22.58% | 24 | 23.08% |
| ≤ 100% | 268 | 21.83% | 30 | 21.75% | 217 | 22.58% | 24 | 23.08% |

**Panel C. Break flags, 2020, denominator and EU-27 benchmark**

| Analysis | Value |
|---|---|
| D_GE4 C, pooled, including all b-flagged country-years (n = 304) | 21.49% |
| D_GE4 C, pooled, main sample (n = 268) | 21.83% |
| FAT F, pooled, including all b-flagged country-years (n = 244) | 22.53% |
| FAT F, pooled, main sample (n = 214) | 22.57% |
| 2020 separately: D_GE4 C / G / F / H / Q (30 countries) | 20.60% / 12.56% / 11.10% / 8.81% / 8.88% |
| 2020 separately: FAT F / H / C / A / G (24 countries) | 22.54% / 15.83% / 14.79% / 10.58% / 7.34% |
| 2024 D_GE4 C, total-accident denominator vs 21-section denominator | 21.64% vs 21.75% |
| 2024 D_GE4 F, total-accident denominator vs 21-section denominator | 11.42% vs 11.65% |
| 2024 FAT F, total-accident denominator vs 21-section denominator | 22.50% vs 22.56% |
| 2024 FAT H, total-accident denominator vs 21-section denominator | 15.38% vs 16.00% |
| EU-27 aggregate 2024 D_GE4 C / F / G / Q / H (21-section denominator) | 18.48% / 12.78% / 12.51% / 12.35% / 9.34% |
| EU-27 aggregate 2024 FAT F / H / C / A / G (21-section denominator) | 23.30% / 16.13% / 13.99% / 12.25% / 8.26% |
| EU-27 aggregate 2024 unknown section share, D_GE4 / FAT | 0.78% / 1.07% |
| EU-27 aggregate 2023 D_GE4 C / F; FAT F / H | 18.65% / 13.03%; 24.41% / 16.62% |

### Table 7. Accident share compared with employment share in the main sample

**Panel A. 2024, non-fatal accidents (D_GE4), 30 countries**

| NACE section | Accident share, median % | Employment share, median % | Excess share, median pp (95% CI) | Representation ratio (95% CI) | Rate per 100,000 employed, median | Pooled rate per 100,000 employed |
|---|---|---|---|---|---|---|
| A Agriculture, forestry and fishing | 2.79 | 2.76 | +0.15 (−0.52 to 1.16) | 1.07 (0.69 to 1.57) | 895.8 | 1834.3 |
| C Manufacturing | 21.75 | 12.92 | +6.79 (4.22 to 9.22) | 1.44 (1.34 to 1.64) | 1207.4 | 1671.0 |
| F Construction | 11.65 | 7.20 | +4.66 (2.54 to 6.13) | 1.63 (1.26 to 1.91) | 1216.9 | 2679.8 |
| G Wholesale and retail trade | 12.63 | 12.82 | −0.41 (−1.13 to 0.32) | 0.97 (0.92 to 1.03) | 741.1 | 1335.8 |
| H Transportation and storage | 9.21 | 5.41 | +3.86 (2.85 to 4.61) | 1.71 (1.57 to 1.89) | 1393.7 | 2411.0 |
| Q Human health and social work | 8.03 | 9.71 | −0.24 (−2.00 to 0.77) | 0.96 (0.79 to 1.08) | 772.8 | 1508.1 |

**Panel B. 2024, fatal accidents (FAT), 23 countries**

| NACE section | Accident share, median % | Employment share, median % | Excess share, median pp (95% CI) | Representation ratio (95% CI) | Rate per 100,000 employed, median | Pooled rate per 100,000 employed |
|---|---|---|---|---|---|---|
| A Agriculture, forestry and fishing | 11.39 | 2.76 | +6.70 (2.37 to 13.16) | 2.75 (1.63 to 4.99) | 5.2 | 6.5 |
| C Manufacturing | 15.40 | 15.93 | −2.27 (−3.59 to 1.78) | 0.90 (0.79 to 1.16) | 1.6 | 1.5 |
| F Construction | 22.56 | 7.14 | +15.72 (10.94 to 18.72) | 3.06 (2.39 to 3.54) | 4.7 | 5.6 |
| G Wholesale and retail trade | 8.00 | 12.99 | −5.22 (−7.23 to −3.64) | 0.53 (0.43 to 0.75) | 0.9 | 1.1 |
| H Transportation and storage | 16.00 | 5.61 | +10.97 (7.10 to 14.79) | 3.11 (2.19 to 3.55) | 4.0 | 5.0 |
| Q Human health and social work | 0.97 | 9.54 | −7.78 (−9.95 to −6.70) | 0.11 (0.00 to 0.21) | 0.2 | 0.4 |

**Panel C. Pooled main sample, 2015–2024 excluding 2020 (D_GE4: 268 country-years, 31 countries; FAT: 214 country-years, 28 countries)**

| Severity and NACE section | Accident share, median % | Employment share, median % | Excess share, median pp (95% CI) | Representation ratio (95% CI) |
|---|---|---|---|---|
| D_GE4 A | 3.10 | 3.22 | −0.03 (−0.65 to 0.69) | 0.99 (0.70 to 1.29) |
| D_GE4 C | 21.83 | 13.21 | +7.14 (4.85 to 10.14) | 1.48 (1.33 to 1.66) |
| D_GE4 F | 10.79 | 7.00 | +4.41 (2.34 to 5.54) | 1.66 (1.34 to 1.86) |
| D_GE4 G | 12.09 | 13.23 | −1.17 (−1.90 to −0.56) | 0.91 (0.86 to 0.96) |
| D_GE4 H | 9.28 | 5.31 | +3.68 (2.85 to 4.52) | 1.66 (1.56 to 1.87) |
| D_GE4 Q | 7.81 | 9.39 | −0.89 (−2.33 to 0.21) | 0.89 (0.74 to 1.03) |
| FAT A | 13.71 | 3.32 | +8.03 (4.11 to 11.93) | 3.16 (1.98 to 4.63) |
| FAT C | 14.76 | 15.59 | −1.75 (−3.75 to 0.51) | 0.90 (0.79 to 1.02) |
| FAT F | 22.57 | 6.97 | +15.51 (13.03 to 17.00) | 3.06 (2.74 to 3.49) |
| FAT G | 7.78 | 13.45 | −6.29 (−7.41 to −5.38) | 0.53 (0.48 to 0.60) |
| FAT H | 16.94 | 5.33 | +11.24 (9.38 to 14.50) | 3.09 (2.70 to 3.55) |
| FAT Q | 0.89 | 9.35 | −7.94 (−10.98 to −6.73) | 0.11 (0.00 to 0.17) |

Accident share = share of the 21-section accident sum; employment share = share of the 21-section employment sum (Eurostat lfsa_egan2, unit THS_PER, sex total, age 20–64). Excess share = accident share minus employment share. Representation ratio = accident share divided by employment share, equivalent to the section accident rate divided by the all-section rate. Rates per 100,000 employed are reported as relative comparisons because the employment data cover ages 20–64 in a sample survey. Percentile 95% confidence intervals from 2,000 country-cluster bootstrap replicates (seed 20261223).

### Table 8. Change in accident share and employment share between 2015 and 2024, paired main-sample countries

**Panel A. Non-fatal accidents (D_GE4), 30 paired countries**

| NACE section | Accident share change, median pp (95% CI) | Employment share change, median pp | Excess share change, median pp (95% CI) | Sign test p | Change in rate per 100,000 employed, median | Change in representation ratio, median |
|---|---|---|---|---|---|---|
| A Agriculture, forestry and fishing | −0.54 (−1.08 to −0.20) | −0.89 | +0.32 (0.10 to 0.93) | 0.0428 | +6.55 | +0.126 |
| C Manufacturing | −1.80 (−2.57 to −1.21) | −0.88 | −0.97 (−1.74 to −0.50) | 0.0428 | −249.87 | −0.039 |
| F Construction | −0.27 (−0.88 to 0.97) | +0.20 | −0.73 (−1.30 to 0.44) | 0.2005 | −109.01 | −0.058 |
| G Wholesale and retail trade | +0.22 (−0.18 to 1.01) | −1.04 | +1.25 (0.86 to 2.01) | 0.0014 | +6.09 | +0.099 |
| H Transportation and storage | +0.25 (−0.20 to 0.81) | −0.05 | +0.45 (−0.20 to 0.68) | 0.2005 | −141.70 | +0.060 |
| Q Human health and social work | +1.63 (1.15 to 2.03) | +0.85 | +0.74 (0.23 to 1.95) | 0.0161 | +8.97 | +0.072 |

**Panel B. Fatal accidents (FAT), 23 paired countries**

| NACE section | Accident share change, median pp (95% CI) | Employment share change, median pp | Excess share change, median pp (95% CI) | Sign test p | Change in rate per 100,000 employed, median | Change in representation ratio, median |
|---|---|---|---|---|---|---|
| A Agriculture, forestry and fishing | +0.56 (−2.25 to 4.00) | −0.94 | +2.24 (−0.22 to 5.01) | 0.2100 | +0.64 | +0.731 |
| C Manufacturing | −3.30 (−6.12 to −1.91) | −0.69 | −3.25 (−5.43 to −0.53) | 0.0931 | −0.63 | −0.176 |
| F Construction | +1.67 (−3.15 to 3.91) | +0.15 | +0.94 (−1.82 to 2.76) | 0.4049 | −0.57 | +0.060 |
| G Wholesale and retail trade | −0.16 (−2.28 to 0.85) | −1.06 | +0.52 (−1.09 to 1.88) | 1.0000 | −0.14 | +0.035 |
| H Transportation and storage | +0.22 (−2.77 to 1.32) | −0.07 | +0.17 (−2.67 to 0.75) | 1.0000 | −2.11 | −0.162 |
| Q Human health and social work | 0.00 (−0.10 to 0.97) | +0.71 | −0.98 (−1.35 to −0.24) | 0.0931 | 0.00 | 0.000 |

Change = value in 2024 minus value in 2015 within the same country. Employment share change is the median within-country change in the employment share. Excess share change = change in accident share minus change in employment share; its 95% confidence interval comes from the country-cluster bootstrap (2,000 replicates, seed 20261223), and the two-sided sign test p value is reported as a descriptive summary without an additional testing family. D_GE4: accidents with at least four days of absence; FAT: fatal accidents.

### Figure legends

- **Figure 1.** Flow diagram of sample construction: Eurostat ESAW hsw_n2_01 and hsw_n2_02 country-years for 31 countries, 2015–2024 (310 potential country-years), 304 country-years with a reported total and 304 valid country-years for each severity category, main-sample selection (unknown section share ≤ 0.20 and no break-in-series flag; FAT additionally ≥ 20 fatal accidents), and the 2024 main samples (30 countries for D_GE4; 23 countries for FAT).
- **Figure 2.** Annual median industry share with interquartile range and number of countries, 2015–2024, main sample: D_GE4 manufacturing (C), wholesale and retail trade (G), construction (F), transportation and storage (H) and human health and social work (Q), and FAT construction (F), transportation and storage (H), manufacturing (C), agriculture (A) and wholesale and retail trade (G); 2020 is shown separately.
- **Figure 3.** Country-specific industry share in 2024: D_GE4 manufacturing (C) for the 30 main-sample countries and FAT construction (F) for the 23 main-sample countries, ordered by the country-specific share.
- **Figure 4.** Within-country-year difference between FAT and D_GE4 industry shares (FAT minus D_GE4), pooled main sample and 2024, by NACE section.

---

## References

1. Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health **50**, 73–82. DOI: 10.5271/sjweh.4132.
2. Eurostat. Non-fatal accidents at work by NACE Rev. 2 activity and sex (hsw_n2_01) [online database]. DOI 10.2908/HSW_N2_01. https://ec.europa.eu/eurostat/databrowser/ (accessed December 24, 2026).
3. Eurostat. Fatal accidents at work by NACE Rev. 2 activity (hsw_n2_02) [online database]. DOI 10.2908/HSW_N2_02. https://ec.europa.eu/eurostat/databrowser/ (accessed December 24, 2026).
4. European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. DOI: 10.2785/40882.
5. Eurostat. Accidents at work - statistics by economic activity. Statistics Explained. https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_-_statistics_by_economic_activity (accessed December 24, 2026).
6. Rađenović T (2023) Analysis of the accidents at work in the European Union. Facta Universitatis, Series: Working and Living Environmental Protection, 157. DOI: 10.22190/fuwlep2303157r.
7. Merisalu E, Leppälä J, Jakob M, Rautiainen RH (2019) Variation in Eurostat and national statistics of accidents in agriculture. Agronomy Research. DOI: 10.15159/ar.19.190.
8. Fuentes-Bargues JL, Sánchez-Lite A, González-Gaya C, Artacho-Ramírez MA (2023) Descriptive analysis and a proposal for a predictive model of fatal occupational accidents in Spain. Heliyon **9**, e22219. DOI: 10.1016/j.heliyon.2023.e22219.
9. Heimonen A, Nousiainen K, Lassila H, Kaukiainen A (2023) Work-related head injury and industry sectors in Finland: causes and circumstances. Int Arch Occup Environ Health **96**, 577–586. DOI: 10.1007/s00420-022-01950-9.
10. Estudillo B, Carretero-Gómez JM, Forteza FJ (2024) The impact of occupational accidents on economic performance: evidence from the construction. Safety Science **177**, 106571. DOI: 10.1016/j.ssci.2024.106571.
11. Carrillo-Castrillo JA, Rubio-Romero JC, Onieva L (2013) Causation of severe and fatal accidents in the manufacturing sector. Int J Occup Saf Ergon **19**, 423–434. DOI: 10.1080/10803548.2013.11076999.
12. de las Heras-Rosas C, Suárez-Cebador M, Salguero-Caparrós F, Rubio-Romero JC (2025) Analysis of the main components precursors of occupational accidents in the construction industry in Spain (2003–2022). Safety Science **190**, 106902. DOI: 10.1016/j.ssci.2025.106902.
13. Akay AO, Akgül M, Esin Aİ, Demir M, Şentürk N, Öztürk T (2021) Evaluation of occupational accidents in forestry in Europe and Turkey by k-means clustering analysis. Turk J Agric For **45**, 495–509. DOI: 10.3906/tar-2010-55.
14. Ceylan H, Doğan V (2026) Fatal occupational accidents in Türkiye: a comparative analysis with European countries and an evaluation of official and alternative data sources. Uluborlu Mesleki Bilimler Dergisi **9**, 1–21. DOI: 10.71445/umbd.1931952.
15. Win KN, Trivedi A, Lai A, Hasylin H, Abdul-Mumin KH (2021) Non-fatal occupational accidents in Brunei Darussalam. Ind Health **59**, 193–200. DOI: 10.2486/indhealth.2020-0174.
16. Vyas H, Das S, Mehta S (2011) Occupational injuries in automobile repair workers. Ind Health **49**, 642–651. DOI: 10.2486/indhealth.ms1294.
17. Ichihara G, Matsukawa T, Kitamura F, Yokoyama K (2019) Risk factors for occupational accidents in agricultural enterprises in Japan. Ind Health **57**, 627–636. DOI: 10.2486/indhealth.2017-0218.
18. Lombardi M, Fargnoli M, Parise G (2019) Risk profiling from the European Statistics on Accidents at Work (ESAW) accidents' databases: a case study in construction sites. Int J Environ Res Public Health **16**, 4748. DOI: 10.3390/ijerph16234748.
19. Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, Martín-Bustamante M (2015) How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Safety Science **79**, 72–79. DOI: 10.1016/j.ssci.2015.05.005.
20. Kreshpaj B, Bodin T, Wegman DH, Matilla-Santander N, Burström B, Kjellberg K, Davis LK, Hemmingsson T, Jönsson J, Håkansta C, Orellana C (2021) Under-reporting of non-fatal occupational injuries among precarious and non-precarious workers in Sweden. Occup Environ Med **79**, 3–9. DOI: 10.1136/oemed-2021-107856.
21. Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A (2023) Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics **56**, 2931–2946. DOI: 10.1080/00036846.2023.2203458.
22. Coelho DA (2020) Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe. Sigurnost **62**(3). DOI: 10.31306/s.62.3.5.
23. Eurostat. Employed persons by economic activity (NACE Rev. 2) (lfsa_egan2) [online database]. DOI 10.2908/LFSA_EGAN2. https://ec.europa.eu/eurostat/databrowser/ (accessed December 24, 2026).
24. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet **370**, 1453–1457. DOI: 10.1016/S0140-6736(07)61602-X.
