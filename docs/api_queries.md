# Eurostat API queries and retrieval log

All requests were made on 24 December 2026 to the Eurostat dissemination API (JSON-stat 2.0):
`https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<dataset>?<parameters>`

Common parameters in all requests: `format=JSON`, `lang=EN`.

## Datasets

- `hsw_n2_01` — Non-fatal accidents at work by NACE Rev. 2 activity and sex; DOI `10.2908/HSW_N2_01`; API last update 21 October 2026.
  - `unit = NR` (counts); `sex = T` (total). No explicit `geo`, `time` or `nace_r2` filter was applied in the request; all categories returned by the API were cached and the analysis then selected the 31 countries and 21 NACE sections.
  - Dimensions returned: `freq = 1`, `unit = 1`, `nace_r2 = 112`, `sex = 1`, `geo = 35`, `time = 10` (2015–2024).
  - `nace_r2`: 21 NACE Rev. 2 sections (A to U), 2-digit divisions and groups, aggregate `A_C-N`, `TOTAL` and `UNK` (112 codes). The analysis restricted to the 21 sections, `TOTAL` and `UNK`.
  - `geo`: the 31 two-letter country codes AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK, plus aggregate codes EU27_2020, EU28, EU27_2007 and EU15 (35 categories). Aggregates are excluded from the country-level analysis; EU27_2020 is used only as a published benchmark. The UK has no data from 2019 onward.
- `hsw_n2_02` — Fatal accidents at work by NACE Rev. 2 activity; DOI `10.2908/HSW_N2_02`; API last update 21 October 2026.
  - `unit = NR`; the table has no sex dimension. Dimensions returned: `freq = 1`, `unit = 1`, `nace_r2 = 112`, `geo = 35`, `time = 10` (2015–2024). Same activity and geography categories as `hsw_n2_01`.
- `lfsa_egan2` — Employed persons by economic activity (NACE Rev. 2); DOI `10.2908/LFSA_EGAN2`; API last update 10 December 2026.
  - Parameters: `unit = THS_PER` (thousands of persons), `sex = T`, `age = Y20-64`, `geo` = the 31 country codes, `time` = 2015–2024, `nace_r2` = `TOTAL`, `NRP` and the 21 sections.
  - Dimensions returned: `freq = 1`, `unit = 1`, `sex = 1`, `age = 1`, `nace_r2 = 23`, `geo = 31`, `time = 10`.

## Requests and caches

- Request 1 — `hsw_n2_01` counts, cache `data_cache/hsw_n2_01_NR_all.json` (size 1, 1, 112, 1, 35, 10). Used by `code/stage1_industry_check.py`, and required offline by `code/build_industry_panel.py` and `code/make_figures.py`.
- Request 2 — `hsw_n2_02` counts, cache `data_cache/hsw_n2_02_NR_all.json` (size 1, 1, 112, 35, 10). Used by the same scripts.
- Request 3 — `lfsa_egan2` employment, cache `data_cache/lfsa_egan2_THS_PER_T_Y20-64_2015-2024.json` (size 1, 1, 1, 1, 23, 31, 10; 6,529 cells). Used by `code/check_employment_denominator.py` and `code/analyze_employment_denominator.py`.

## Flag and status handling

- The only quality flags in the returned `hsw_n2_01` and `hsw_n2_02` caches are break-in-series (`b`) and provisional (`p`).
- `hsw_n2_01` (`D_GE4`): `b` flag in 34 country-years (2017 DE, FR; 2019 ES; 2020: 29 countries; 2022 FR; 2023 NO); `p` flag in 1 country-year (2023 EL).
- `hsw_n2_02` (`FAT`): `b` flag in 36 country-years (2017 DE, FR; 2019 ES; 2020: 30 countries; 2022 FR; 2023 NO, EL).
- Union of `b`-flagged country-years: 36 (2017: 2; 2019: 1; 2020: 30; 2022: 1; 2023: 2). Neither 2015 nor 2024 carries a `b` flag, which supports their use as the paired endpoint years. All 30 country-years in 2020 carry a `b` flag, so the main sample contains no 2020 observation; 2020 is reported separately and retained in the flagged-year sensitivity analysis.
- The main sample excludes country-years with a `b` flag and those with an unknown section (`UNK` / `TOTAL`) share above 0.20; fatal country-years additionally require `TOTAL` ≥ 20. `results/Table_S1_country_year_full.csv` records the exclusion reason for every country-year.

## Data-quality notes

- Non-fatal (`D_GE4`): a reported `TOTAL` was present in 304 of 310 country-years; all 304 were valid (21-section sum > 0). The coverage ratio (21-section sum / `TOTAL`) had a median of 0.9998 (Q1 0.9929; Q3 1.0000) and was at least 0.95 in 95.39% of valid country-years. The unknown section share had a median of 0.01%, a maximum of 16.27% (IT 2020), and all 304 valid country-years were at or below 20%.
- Fatal (`FAT`): a reported `TOTAL` was present in 304 of 310 country-years; all 304 were valid. The coverage ratio had a median of 1.0000 and was at least 0.95 in 91.45% of valid country-years. The unknown section share had a median of 0%, a maximum of 31.25% (DK 2024), and 99.01% of valid country-years were at or below 20%; three country-years exceeded 20% — Czechia 2018 (21.14%), Norway 2022 (29.03%) and Denmark 2024 (31.25%).
- In 2024, the `FAT` total across the 30 valid countries had a median of 40 fatal accidents and a minimum of 4; the number of countries with fewer than 10 / 20 / 30 / 50 fatal accidents was 4 / 6 / 11 / 17.
- Employment denominator (`lfsa_egan2`): all 268 non-fatal and 214 fatal main-sample country-years had an employment total and at least 15 of the 21 sections non-zero in 2024; across the main sample at least 17 of the 21 sections were available in every country-year, and the 21-section employment sum divided by the employment total had a median of 0.998. The labour force survey is a sample survey restricted to ages 20–64 and measures headcounts, so rates per 100,000 employed are relative comparisons only.
- EU-27 aggregate, 2024 (as published in the same tables): non-fatal total 2,780,969, 21-section sum 2,759,353, unknown 21,616 (0.78%); fatal total 3,367, 21-section sum 3,330, unknown 36 (1.07%).
