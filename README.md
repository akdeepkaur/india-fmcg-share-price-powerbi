# Indian FMCG: Do Fundamentals Move Share Prices? (Power BI)

A 4-page Power BI dashboard testing whether earnings, profit, assets, liabilities and valuation explain share price moves for five Indian FMCG companies: **Hindustan Unilever, Nestle India, ITC, Dabur India and Marico** (FY2017 to FY2026).

**[View Full PDF Report](FMCG_Share_Price_Analysis.pdf)**

## Dashboard preview

### 1. Overview
![Overview](screenshots/01_overview.png)

### 2. Company Deep Dive
![Company Deep Dive](screenshots/02_company_deep_dive.png)

### 3. What moves the price?
![What moves the price?](screenshots/03_what_moves_the_price.png)

### 4. Insights and Notes
![Insights and Notes](screenshots/04_insight_and_notes.png)

## Key findings
- **Price returns (Apr 2016 to Nov 2026, adjusted close):** Nestle India +420%, Marico +333%, Hindustan Unilever +174%, ITC +98%, Dabur +72%.
- **Earnings growth is a weak guide to the price in the same year.** EPS and price moved the same way in about 56% of years for Dabur, HUL and ITC, about 75% for Nestle and about 89% for Marico.
- **Valuation explains much of the gap.** Nestle traded at 62 to 90 times earnings and ITC at 13 to 32. P/E fell for four of the five companies between FY2021 and FY2026 (Marico is the exception), so prices lagged earnings in several years.
- **Balance-sheet growth did not predict the price**Balance-sheet growth did not predict the price.** Dabur's assets grew in eight of nine years (up to 16%), yet its price fell in four of nine years. Dabur, HUL, ITC and Nestle all carry little debt (debt-to-equity under 0.3).
- **One-offs distort the picture.** ITC FY2025 and HUL FY2026 profits appear to include demerger-related gains. Excluding those years lifts their match rates from 56% to about 63%.

## Dashboard pages
Overview · Company Deep Dive · What moves the price? · Insights and Notes

## Tools and method
Python (price download) · Excel and Power Query (cleaning) · Star-schema data model · DAX measures (growth rates, P/E, debt-to-equity, ROE, price return, Match Rate) · Power BI Desktop

- **Match Rate** = the share of years in which EPS growth and price change were both positive or both negative.
- Nestle's share count was restated for its 10-for-1 split and 1-for-1 bonus issue, so EPS matches Yahoo's adjusted prices.
- Nestle's overlapping 15-month period ending March 2024 was excluded.
- Returns use adjusted close; P/E uses close.

## Files
- `FMCG_Share_Price_Analysis.pbix`: Power BI file (open with Power BI Desktop on Windows)
- `FMCG_Share_Price_Analysis.pdf`: all 4 pages as a PDF
- `get_prices.py`: downloads daily prices from Yahoo Finance
- `screenshots/`: page screenshots

## Data sources
Prices: Yahoo Finance (via `yfinance`). Financials: Screener.in (consolidated), exported to Excel and cleaned with Power Query.

## How to reproduce
1. Run `pip install yfinance pandas`, then `python get_prices.py` to create `raw_data/prices.csv`.
2. Export each company's financials from [Screener.in](https://www.screener.in) (Export to Excel) and clean them with Power Query.
3. Open the `.pbix` in Power BI Desktop. The data source paths point to the author's local folders, so go to **Home → Transform data → Data source settings** and repoint them to your copies.

## Limitations
- Small sample (about 45 company-years): the patterns are descriptive, not proof of cause.
- P/E uses the fiscal year-end price, before results were announced.
- Nestle changed its year-end from December to March, so its FY2025 growth spans a gap.
- Demergers (ITC Hotels, HUL's ice-cream business) may not be fully adjusted in Yahoo prices.
- HUL's FY2021 assets jump (+241%) reflects the GSK Consumer merger.
- No IPO analysis: all five companies have been listed for many years.

## Author
Akdeep Kaur · [github.com/akdeepkaur](https://github.com/akdeepkaur)
