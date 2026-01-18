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


# =================================================
# Toy daily returns (2 assets)
# =================================================
np.random.seed(1)
dates = pd.date_range("2021-01-01", periods=252)

returns_df = pd.DataFrame(
    {
        "AAPL": np.random.normal(0.0006, 0.01, size=252),
        "MSFT": np.random.normal(0.0005, 0.009, size=252),
    },
    index=dates,
)


# =================================================
# Portfolio weights
# =================================================
assets = ["AAPL", "MSFT"]

# Equal-weight portfolio
ew_weights = equal_weight_portfolio(assets)

# Value-weight portfolio
market_caps = pd.Series(
    {
        "AAPL": 2.8e12,
        "MSFT": 3.0e12,
    }
)
vw_weights = value_weight_portfolio(market_caps)


# =================================================
# Asset-level return attribution (FIXED VERSION)
# =================================================
def asset_attribution(returns: pd.DataFrame, weights: pd.Series) -> pd.Series:
    """
    Asset-level arithmetic return contribution share.

    Contribution_i = sum_t (w_i * r_{i,t})
    Share_i = Contribution_i / sum_i Contribution_i
    """
    # 每个资产在每期的加权收益
    weighted_returns = returns.mul(weights, axis=1)

    # 每个资产的总贡献（Series）
    asset_contrib = weighted_returns.sum(axis=0)

    # 组合总贡献（scalar）
    total_contrib = asset_contrib.sum()

    if total_contrib == 0:
        return asset_contrib * 0.0

    return asset_contrib / total_contrib


# =================================================
# Compute attribution
# =================================================
ew_attr = asset_attribution(returns_df, ew_weights)
vw_attr = asset_attribution(returns_df, vw_weights)


# =================================================
# Combine into attribution table
# =================================================
attribution_table = pd.DataFrame(
    {
        "Equal-weight Contribution": ew_attr,
        "Value-weight Contribution": vw_attr,
    }
)

print("\nAsset-level Return Attribution")
print(attribution_table)