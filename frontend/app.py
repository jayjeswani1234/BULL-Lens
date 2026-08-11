"""
Bull Lens — Interactive Frontend
=================================
A Streamlit dashboard for exploring alpha factor performance using the
`bulllens` library, without writing any code.

Run locally:
    pip install -r frontend/requirements.txt
    pip install -e ..            # installs bulllens itself (from repo root)
    streamlit run frontend/app.py

Workflow:
    1. Upload a factor CSV (dates as rows, assets as columns, factor values as cells)
       and a prices CSV (same shape, close prices).
       -- or --
       Use the built-in synthetic demo dataset to try the tool immediately.
    2. Choose quantiles / forward periods.
    3. Click "Run Analysis" to generate the tear sheet charts inline.
"""

import io

import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Bull Lens", page_icon="🐂", layout="wide")


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def load_csv(uploaded_file) -> pd.DataFrame:
    df = pd.read_csv(uploaded_file, index_col=0, parse_dates=True)
    return df


def make_demo_data(n_days: int = 252, seed: int = 7):
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2023-01-01", periods=n_days, freq="B")
    assets = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA", "NVDA", "META", "NFLX"]

    factor = pd.DataFrame(rng.normal(size=(n_days, len(assets))), index=dates, columns=assets)
    returns = rng.normal(loc=0.0005, scale=0.02, size=(n_days, len(assets)))
    prices = pd.DataFrame(100 * np.exp(np.cumsum(returns, axis=0)), index=dates, columns=assets)
    return factor, prices


def try_import_bulllens():
    try:
        import bulllens  # noqa: F401
        return bulllens
    except ImportError:
        return None


# ---------------------------------------------------------------------------
# Sidebar — inputs
# ---------------------------------------------------------------------------

st.sidebar.title("🐂 Bull Lens")
st.sidebar.caption("Performance analysis of predictive (alpha) stock factors")

data_source = st.sidebar.radio(
    "Data source",
    ["Use demo data", "Upload my own CSVs"],
    help="Demo data lets you try the dashboard instantly with synthetic factor/price data.",
)

if data_source == "Upload my own CSVs":
    factor_file = st.sidebar.file_uploader("Factor CSV (dates x assets)", type=["csv"])
    price_file = st.sidebar.file_uploader("Prices CSV (dates x assets)", type=["csv"])
else:
    factor_file = price_file = None

quantiles = st.sidebar.slider("Number of quantiles", min_value=2, max_value=10, value=5)
periods_str = st.sidebar.text_input("Forward return periods (comma-separated days)", value="1,5,10")
run_button = st.sidebar.button("Run Analysis", type="primary")

st.sidebar.divider()
bulllens_mod = try_import_bulllens()
if bulllens_mod is None:
    st.sidebar.warning(
        "The `bulllens` package isn't installed in this environment yet. "
        "The dashboard will still show your data and preview charts, but full "
        "tear-sheet metrics (IC, quantile returns, turnover) require "
        "`pip install -e .` from the repo root."
    )
else:
    st.sidebar.success("bulllens package detected ✓")


# ---------------------------------------------------------------------------
# Main content
# ---------------------------------------------------------------------------

st.title("Bull Lens Dashboard")
st.write(
    "Upload a factor and price panel, or use the demo dataset, to explore "
    "quantile returns, information coefficient (IC), and turnover — no code required."
)

if run_button:
    try:
        periods = tuple(int(p.strip()) for p in periods_str.split(",") if p.strip())
    except ValueError:
        st.error("Forward periods must be a comma-separated list of integers, e.g. `1,5,10`.")
        st.stop()

    if data_source == "Use demo data":
        factor_df, price_df = make_demo_data()
        st.info("Using synthetic demo data (8 assets, 252 trading days).")
    else:
        if factor_file is None or price_file is None:
            st.error("Please upload both a factor CSV and a prices CSV.")
            st.stop()
        factor_df = load_csv(factor_file)
        price_df = load_csv(price_file)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Factor preview")
        st.dataframe(factor_df.head(10), use_container_width=True)
    with col2:
        st.subheader("Price preview")
        st.dataframe(price_df.head(10), use_container_width=True)

    if bulllens_mod is not None:
        with st.spinner("Cleaning factor data and computing forward returns..."):
            factor_data = bulllens_mod.utils.get_clean_factor_and_forward_returns(
                factor_df.stack(),
                price_df,
                quantiles=quantiles,
                periods=periods,
            )

        st.success(f"Prepared {len(factor_data):,} factor observations.")

        st.subheader("Mean return by quantile")
        mean_ret, std_err = bulllens_mod.performance.mean_return_by_quantile(factor_data)
        st.bar_chart(mean_ret)

        st.subheader("Information Coefficient over time")
        ic = bulllens_mod.performance.factor_information_coefficient(factor_data)
        st.line_chart(ic)

        st.subheader("Cumulative factor-weighted returns")
        try:
            factor_returns = bulllens_mod.performance.factor_returns(factor_data)
            cumulative = (1 + factor_returns).cumprod() - 1
            st.line_chart(cumulative)
        except Exception as e:  # pragma: no cover - defensive UI guard
            st.caption(f"Could not compute cumulative returns: {e}")

        with st.expander("Raw factor_data table"):
            st.dataframe(factor_data.head(200), use_container_width=True)
    else:
        st.subheader("Quick preview charts (bulllens not installed)")
        st.caption(
            "These are simple raw-data previews only. Install `bulllens` "
            "(`pip install -e .` from the repo root) to unlock full IC, "
            "quantile-return, and turnover tear sheets."
        )
        st.line_chart(price_df)
        st.line_chart(factor_df)
else:
    st.info("Configure your data source in the sidebar, then click **Run Analysis**.")
