import sys
from pathlib import Path

# -------------------------------------------------
# Make src directory importable
# -------------------------------------------------
current_dir = Path(__file__).resolve().parent
sys.path.append(str(current_dir))

import pandas as pd
from factors import momentum_factor


# -----------------------------
# Minimal test data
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
# Compute momentum
# -----------------------------
momentum = momentum_factor(price_df, lookback=3)

print(momentum)