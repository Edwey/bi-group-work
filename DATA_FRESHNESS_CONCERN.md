# Data Freshness Concern

The source workbook `Ghana_Food_Price_vs_Inflation_Master.xlsx` ends in July 2023. Any dashboard, forecast or alert built from it must be described as a **historical retrospective prototype**, not live monitoring.

Version 1 deliberately uses only this workbook. Newer WFP market observations and official GSS inflation records are needed before making present-day claims.

The workbook contains 5,689 WFP price observations, 3,939 market-level monthly records and 210 monthly records. Markets in scope are Accra, Kumasi, Sekondi/Takoradi, Techiman, Bolgatanga and Wa. Commodities in scope are rice, yam, plantain, beans, gari, meat and tomatoes.

Retail comparisons, implied exchange rates and wholesale-versus-retail conclusions require source fields that are not confirmed in the workbook.

Before publication, verify the workbook inflation figures and base year against official GSS records. Until then, report comparisons as workbook-based only.
