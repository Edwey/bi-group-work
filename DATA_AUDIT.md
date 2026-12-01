# Data Audit

Source: `Ghana_Food_Price_vs_Inflation_Master.xlsx`.

## Sheets

- Summary_&_Tests: rows=69, cols=9
- Monthly_Master_2006_2023: rows=210, cols=19
- Annual_Master_2006_2023: rows=18, cols=15
- Market_Monthly_Master: rows=3939, cols=14
- WFP_Clean_Observations: rows=5689, cols=11

## WFP observations

- Rows: 5689.
- Date range: 2006-01-01 to 2023-07-01.
- Unique months: 210.
- Missing values: 0.
- Exact duplicate rows: 0.
- Duplicate date/market/commodity/unit keys: 0.
- price_per_kg mismatches: 0.
- Non-positive prices: 0.

### Markets

- Accra: 1136
- Kumasi: 1122
- Techiman: 1114
- Sekondi/Takoradi: 882
- Bolga: 863
- Wa: 572

### Price flags

- actual: 3195
- aggregate: 2377
- actual,aggregate: 117

### Units

- 50 KG: 2104
- Bunch: 1139
- 100 Tubers: 757
- 250 KG: 546
- 52 KG: 403
- 10 KG: 380
- 68 KG: 214
- 109 KG: 146

## Monthly structure

- Expected months from 2006-01-01 to 2023-07-01: 211.
- Monthly_Master rows: 210.
- Missing months: 2015-08.
- Market_Monthly_Master rows: 3939.
- Duplicate date/market/group keys: 0.

## Forecast eligibility

- Qualifying series: 10 of 42.
- Rule: at least 36 observed months and at least 80% completeness.

- Accra | Plantain: 174 observed months, 82.5% complete
- Accra | Rice: 206 observed months, 97.6% complete
- Accra | Yam: 208 observed months, 98.6% complete
- Bolga | Rice: 201 observed months, 95.3% complete
- Kumasi | Plantain: 169 observed months, 80.1% complete
- Kumasi | Rice: 204 observed months, 96.7% complete
- Kumasi | Yam: 206 observed months, 97.6% complete
- Techiman | Plantain: 175 observed months, 82.9% complete
- Techiman | Rice: 208 observed months, 98.6% complete
- Techiman | Yam: 208 observed months, 98.6% complete

## Notes

- `price_per_kg_ghs` is the comparable price field.
- Raw `reported_price_ghs` must not be compared across units.
- No wholesale/retail price-type column exists in the workbook.
- August 2015 is a structural gap present in every sheet.
