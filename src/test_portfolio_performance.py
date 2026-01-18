import sys
from pathlib import Path

# -------------------------------------------------
# Make src directory importable
# -------------------------------------------------
current_dir = Path(__file__).resolve().parent
sys.path.append(str(current_dir))

import numpy as np
import pandas as pd

from portfolio import equal_weight_portfolio, value_weight_portfolio
from performance import (
    annualized_return,
    annualized_volatility,
    sharpe_ratio,
    max_drawdown,
)


# -----------------------------
# Toy daily returns (2 assets)
# -----------------------------
np.random.seed(1)
dates = pd.date_range("2021-01-01", periods=252)

returns_df = pd.DataFrame(
    {
        "AAPL": np.random.normal(0.0006, 0.01, size=252),
        "MSFT": np.random.normal(0.0005, 0.009, size=252),
    },
    index=dates,
)

# -----------------------------
# Construct portfolios
# -----------------------------
assets = ["AAPL", "MSFT"]

ew_weights = equal_weight_portfolio(assets)

market_caps = pd.Series(
    {
        "AAPL": 2.8e12,
        "MSFT": 3.0e12,
    }
)

vw_weights = value_weight_portfolio(market_caps)

# -----------------------------
# Portfolio returns
# -----------------------------
ew_portfolio_returns = returns_df @ ew_weights
vw_portfolio_returns = returns_df @ vw_weights

# -----------------------------
# Performance evaluation
# -----------------------------
def evaluate_portfolio(returns: pd.Series, name: str):
    ann_ret = annualized_return(returns)
    ann_vol = annualized_volatility(returns)
    sharpe = sharpe_ratio(returns)
    cumulative = (1 + returns).cumprod()
    mdd = max_drawdown(cumulative)

    print(f"\n{name}")
    print(f"Annualized return: {ann_ret:.4f}")
    print(f"Annualized volatility: {ann_vol:.4f}")
    print(f"Sharpe ratio: {sharpe:.4f}")
    print(f"Max drawdown: {mdd:.4f}")


evaluate_portfolio(ew_portfolio_returns, "Equal-weight portfolio")
evaluate_portfolio(vw_portfolio_returns, "Value-weight portfolio")