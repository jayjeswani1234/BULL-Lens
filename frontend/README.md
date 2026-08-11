# Bull Lens Frontend

A lightweight [Streamlit](https://streamlit.io) dashboard for exploring alpha
factor performance with the `bulllens` library — no notebook or code required.

## Features

- Upload your own factor + price CSVs, or use the built-in synthetic demo data
- Adjustable quantiles and forward-return periods
- Interactive charts: mean return by quantile, Information Coefficient (IC)
  over time, and cumulative factor-weighted returns
- Graceful fallback preview if `bulllens` isn't installed yet

## Setup

```bash
# From the repository root
pip install -e .                       # install bulllens itself
pip install -r frontend/requirements.txt

streamlit run frontend/app.py
```

Then open the URL Streamlit prints (typically http://localhost:8501).

## CSV format

Both the factor and price CSVs should be wide panels:

| date       | AAPL | GOOGL | MSFT | ... |
|------------|------|-------|------|-----|
| 2023-01-03 | 0.12 | -0.05 | 0.33 | ... |
| 2023-01-04 | 0.08 | 0.02  | 0.11 | ... |

- **Factor CSV**: each cell is the alpha factor value for that asset on that date.
- **Prices CSV**: each cell is the (close) price for that asset on that date.

## Notes

This is intentionally a thin UI layer over `bulllens.utils` and
`bulllens.performance` — it does not reimplement any analysis logic, so
improvements to the core library are automatically reflected here.
