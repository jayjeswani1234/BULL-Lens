# Bull Lens 🐂

**Performance analysis of predictive (alpha) stock factors — with an interactive dashboard.**

[Quick Start](#quick-start) • [Frontend](#interactive-dashboard) • [Development](#development) • [License](#license)



---

## Overview

Bull Lens is a Python library for performance analysis of predictive (alpha) stock factors. It helps quant researchers and traders evaluate how well a signal predicts future returns — via Information Coefficient (IC), quantile returns, turnover, and full tear-sheet reports — and now ships with a point-and-click Streamlit dashboard on top.

## ✨ Features

- **📊 Comprehensive analysis** — factor performance, IC analysis, quantile-based returns
- **📈 Rich visualizations** — matplotlib/seaborn tear sheets, plus an interactive Streamlit dashboard
- **🔄 Turnover analysis** — alpha decay and portfolio turnover metrics
- **📝 Tear sheets** — automated, comprehensive factor analysis reports
- **🎯 Event studies** — analysis for event-driven strategies
- **⚡ Fast** — vectorized pandas/numpy calculations
- **🧪 Well tested** — test suite across Python 3.8–3.13

## Project Structure

```
bulllens/
├── bulllens/              # core library (utils, performance, plotting, tears)
├── frontend/               # Streamlit dashboard
│   ├── app.py
│   ├── requirements.txt
│   └── README.md
├── tests/                  # pytest suite
├── requirements.txt
├── requirements-cn.txt     # China mirror (Gitee-based) install
├── requirements-test.txt
├── setup.py
├── pytest.ini
└── LICENSE
```

> **Note:** the `bulllens/` core package directory must contain your factor-analysis
> source code (`utils.py`, `performance.py`, `plotting.py`, `tears.py`, etc.). If it's
> missing, copy your source into that folder before installing.

## Quick Start

### Prerequisites
- Python 3.8+ (3.11+ recommended)
- numpy, pandas, scipy, matplotlib, seaborn, statsmodels, empyrical, parameterized

### Install

```bash
git clone https://github.com/jay/bulllens.git
cd bulllens

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install numpy pandas         # core deps first
pip install -r requirements.txt
pip install -U -e .              # install bulllens in editable mode

python -c "import bulllens; print('Bull Lens installed OK')"
```

China-based users can substitute `requirements-cn.txt` (Gitee mirror for `empyrical`):

```bash
pip install -r requirements-cn.txt
```

### Usage

```python
import bulllens
import pandas as pd
import numpy as np

dates = pd.date_range('2020-01-01', periods=252, freq='D')
assets = ['AAPL', 'GOOGL', 'MSFT', 'AMZN', 'TSLA']

factor = pd.DataFrame(np.random.randn(252, 5), index=dates, columns=assets)
prices = pd.DataFrame(np.random.randn(252, 5).cumsum() + 100, index=dates, columns=assets)

factor_data = bulllens.utils.get_clean_factor_and_forward_returns(
    factor.stack(), prices, quantiles=5, periods=(1, 5, 10)
)

bulllens.tears.create_full_tear_sheet(factor_data)
```

## Interactive Dashboard

Prefer clicking to coding? Bull Lens ships with a Streamlit frontend:

```bash
pip install -r frontend/requirements.txt
streamlit run frontend/app.py
```

Then open the printed URL (usually `http://localhost:8501`). You can:

- Use the built-in synthetic demo dataset immediately, or upload your own factor/price CSVs
- Adjust quantiles and forward-return periods live
- View quantile returns, IC over time, and cumulative factor-weighted returns as interactive charts

See [`frontend/README.md`](frontend/README.md) for the expected CSV format.

## Core Modules

| Module | Purpose |
|---|---|
| `bulllens.utils` | `get_clean_factor_and_forward_returns()`, `quantize_factor()`, data validation |
| `bulllens.performance` | `factor_information_coefficient()`, `mean_return_by_quantile()`, `factor_returns()`, `factor_alpha_beta()` |
| `bulllens.plotting` | IC, returns, and turnover visualizations |
| `bulllens.tears` | `create_full_tear_sheet()`, `create_returns_tear_sheet()`, `create_information_tear_sheet()`, `create_event_study_tear_sheet()` |

## Development

### Run tests
```bash
pip install -r requirements-test.txt
pytest tests/ -n 4                        # parallel run
pytest tests/test_utils.py -v              # single file
pytest tests/ --cov=bulllens --cov-report=term   # with coverage
```

### Cross-Python testing
```bash
./test_python_versions_simple.sh    # Linux/Mac
test_python_versions_simple.bat     # Windows
```

### Lint
```bash
flake8 bulllens/ --exclude=versioneer.py,_version.py
```

### Build package
```bash
python -m build
```

## CI/CD

- **tests.yml** — cross-platform (Ubuntu, Windows, macOS) tests across Python 3.8–3.13, linting, and coverage
- **publish.yml** — builds and publishes to PyPI on release
- **debug.yml** — manual/debug-branch workflow for CI troubleshooting

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

MIT License — see [LICENSE](LICENSE) for details.

## Citation

```
@software{bulllens,
  title={Bull Lens: Performance analysis of predictive alpha factors},
  author={Jay},
  url={https://github.com/jay/bulllens},
  year={2026}
}
```

---



Made with ❤️ by [Jay](https://github.com/jay)


