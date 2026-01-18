import sys
from pathlib import Path

# -------------------------------------------------
# Make src directory importable
# -------------------------------------------------
current_dir = Path(__file__).resolve().parent
sys.path.append(str(current_dir))

import pandas as pd

from portfolio import equal_weight_portfolio, value_weight_portfolio


# =================================================
# Asset to industry mapping (GICS-style)
# =================================================
asset_to_industry = {
    "AAPL": "Information Technology",
    "MSFT": "Information Technology",
    "XOM": "Energy",
    "CVX": "Energy",
}

industry_map = pd.Series(asset_to_industry)


# =================================================
# Toy asset universe
# =================================================
assets = ["AAPL", "MSFT", "XOM", "CVX"]

# Example market caps
market_caps = pd.Series(
    {
        "AAPL": 2.8e12,
        "MSFT": 3.0e12,
        "XOM": 0.4e12,
        "CVX": 0.35e12,
    }
)

# Original (unconstrained) value-weight portfolio
orig_weights = value_weight_portfolio(market_caps)

print("\nOriginal portfolio weights")
print(orig_weights)


# =================================================
# Compute industry weights
# =================================================
industry_weights = (
    orig_weights
    .groupby(industry_map)
    .sum()
)

print("\nIndustry weights (before constraint)")
print(industry_weights)




# =================================================
# Apply industry weight cap
# =================================================
def apply_industry_cap(
    weights: pd.Series,
    industry_map: pd.Series,
    max_weight: float = 0.10,
) -> pd.Series:
    """
    Cap industry weights and renormalize within each industry.

    Parameters
    ----------
    weights : pd.Series
        Original asset weights.
    industry_map : pd.Series
        Mapping from asset to industry.
    max_weight : float
        Maximum allowed weight per industry.

    Returns
    -------
    pd.Series
        Industry-constrained portfolio weights.
    """
    constrained = weights.copy()

    # Compute industry totals
    industry_totals = constrained.groupby(industry_map).sum()

    for industry, total_weight in industry_totals.items():
        if total_weight > max_weight:
            scale = max_weight / total_weight
            assets_in_industry = industry_map[industry_map == industry].index
            constrained.loc[assets_in_industry] *= scale

    # Renormalize portfolio
    constrained /= constrained.sum()

    return constrained

# =================================================
# Apply constraint and compare
# =================================================
constrained_weights = apply_industry_cap(
    orig_weights,
    industry_map,
    max_weight=0.10
)

print("\nConstrained portfolio weights")
print(constrained_weights)

print("\nIndustry weights (after constraint)")
print(constrained_weights.groupby(industry_map).sum())