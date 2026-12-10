# Retail Customer Pulse

An original, reproducible portfolio project for understanding repeat purchase behaviour in a retail business.

The project uses Python to generate and explore a synthetic customer-order dataset, SQL to answer operational questions, and a small set of export-ready tables for a Power BI dashboard. It follows the same broad analytics theme as the public reference project below, but the data, code, questions, and project structure are independently authored.

Reference inspiration: [customer-trends-data-analysis-SQL-Python-PowerBI](https://github.com/amlanmohanty1/customer-trends-data-analysis-SQL-Python-PowerBI)

## Questions answered

- Which customer cohorts and channels produce the most revenue?
- How does discounting affect average order value and repeat purchase rate?
- Which product categories have the strongest retention?
- Where should a retailer focus loyalty and win-back campaigns?

## Quick start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src\generate_data.py
python src\analyze.py
```

Generated files are written to `data/` and `outputs/`. The SQL file in `sql/` is written for SQLite and can be opened directly in SQLite, DuckDB, or adapted to another warehouse.

## Power BI handoff

Import `outputs\customer_metrics.csv`, `outputs\category_metrics.csv`, and `outputs\monthly_metrics.csv` as separate tables. Suggested report pages are Executive Overview, Customer Segments, Category Performance, and Retention.

## Resume-safe contribution statement

Designed and implemented an end-to-end retail customer analytics project using Python, SQLite, and Power BI-ready exports; generated a reproducible synthetic dataset, engineered customer segments, measured repeat behaviour, and translated findings into campaign recommendations.

## License

This adaptation is released under the MIT License. The reference project is credited above for thematic inspiration; it is not bundled or copied here.
