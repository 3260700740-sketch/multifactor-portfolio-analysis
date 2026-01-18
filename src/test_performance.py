import sys
from pathlib import Path

# -------------------------------------------------
# Make src directory importable
# -------------------------------------------------
current_dir = Path(__file__).resolve().parent
sys.path.append(str(current_dir))

import pandas as pd
import numpy as np

from performance import (
    annualized_return,
    annualized_volatility,
    sharpe_ratio,
    max_drawdown,
)


# -----------------------------
# Toy daily returns
# -----------------------------
np.random.seed(0)
daily_returns = pd.Series(
    np.random.normal(0.0005, 0.01, size=252)
)

# -----------------------------
# Compute metrics
# -----------------------------
ann_ret = annualized_return(daily_returns)
ann_vol = annualized_volatility(daily_returns)
sharpe = sharpe_ratio(daily_returns)

cumulative = (1 + daily_returns).cumprod()
mdd = max_drawdown(cumulative)

print(f"Annualized return: {ann_ret:.4f}")
print(f"Annualized volatility: {ann_vol:.4f}")
print(f"Sharpe ratio: {sharpe:.4f}")
print(f"Max drawdown: {mdd:.4f}")