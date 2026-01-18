import sys
from pathlib import Path

# -------------------------------------------------
# Make src directory importable
# -------------------------------------------------
current_dir = Path(__file__).resolve().parent
sys.path.append(str(current_dir))

import pandas as pd

from factors import momentum_factor
from portfolio import equal_weight_portfolio, value_weight_portfolio


# -----------------------------
# Toy price data (from Step 1)
# -----------------------------
dates = pd.date_range("2020-01-01", periods=5)

price_df = pd.DataFrame(
    {
        "AAPL": [100, 102, 104, 103, 105],
        "MSFT": [200, 198, 199, 201, 202],
    },
    index=dates,
)

# -----------------------------
# Step 1: Compute factor
# -----------------------------
momentum = momentum_factor(price_df, lookback=3)
print("Momentum factor:")
print(momentum)

# -----------------------------
# Step 2: Select assets (top 50%)
# -----------------------------
selected_assets = momentum.sort_values(ascending=False).index.tolist()
print("\nSelected assets:")
print(selected_assets)

# -----------------------------
# Step 3: Construct portfolios
# -----------------------------
ew_weights = equal_weight_portfolio(selected_assets)

market_caps = pd.Series(
    {
        "AAPL": 2.8e12,
        "MSFT": 3.0e12,
    }
).loc[selected_assets]

vw_weights = value_weight_portfolio(market_caps)

print("\nEqual-weight portfolio:")
print(ew_weights)

print("\nValue-weight portfolio:")
print(vw_weights)