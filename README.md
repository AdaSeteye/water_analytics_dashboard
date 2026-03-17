# Water Analytics Dashboard

A water analytics dashboard that processes water usage data from CSV/Excel invoices and generates charts, cost summaries, and simple AI/ML-driven insights.

## What it does

- **Data input:** Upload a CSV or Excel file with water usage (e.g. date/month, consumption in m³, cost, optional tariff). Sample data is included.
- **Processing:** Computes total consumption, total cost, cost per m³, and a monthly summary.
- **Dashboard:** Shows total water consumption, total water cost, a monthly consumption chart, a monthly cost chart, and cost per m³ by month.
- **Insights:** Highlights unusually high consumption months, predicts next month’s usage (simple ML), and describes usage trend (increasing/decreasing/stable).

## Expected data format

Your file should have columns such as:

| Purpose     | Example names                    |
|------------|-----------------------------------|
| Date/Month | `Month`, `Date`, `Billing Period` |
| Consumption| `Water Consumption (m³)`, `Usage`  |
| Cost       | `Water Cost`, `Cost`, `Amount`    |
| Tariff     | `Tariff`, `Rate` (optional)       |

Column names are detected flexibly; the app accepts common variants.

## Project structure

```
├── app.py              # Streamlit app
├── processing/         # Load CSV/Excel, compute metrics
├── dashboard/          # KPIs and charts
├── ml/                 # Anomalies, prediction, trends
├── sample_data/        # Sample water usage CSV
├── scripts/            # Optional Excel sample generator
└── requirements.txt
```
