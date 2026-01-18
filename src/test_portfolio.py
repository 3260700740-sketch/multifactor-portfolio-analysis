import sys
from pathlib import Path

# -------------------------------------------------
# Make src directory importable
# -------------------------------------------------
current_dir = Path(__file__).resolve().parent
sys.path.append(str(current_dir))

import pandas as pd
from portfolio import equal_weight_portfolio, value_weight_portfolio


# -----------------------------
# Minimal test data
# -----------------------------
assets = ["AAPL", "MSFT"]

market_caps = pd.Series(
    {
        "AAPL": 2.8e12,   # example market caps
        "MSFT": 3.0e12,
    }
)

# -----------------------------
# Construct portfolios
# -----------------------------
ew_weights = equal_weight_portfolio(assets)
vw_weights = value_weight_portfolio(market_caps)

print("Equal-weight portfolio:")
print(ew_weights)
print("\nValue-weight portfolio:")
print(vw_weights)