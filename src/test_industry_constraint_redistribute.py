import sys
from pathlib import Path

# -------------------------------------------------
# Make src directory importable
# -------------------------------------------------
current_dir = Path(__file__).resolve().parent
sys.path.append(str(current_dir))

import pandas as pd
from portfolio import value_weight_portfolio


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

market_caps = pd.Series(
    {
        "AAPL": 2.8e12,
        "MSFT": 3.0e12,
        "XOM": 0.4e12,
        "CVX": 0.35e12,
    }
)

# Original (unconstrained) portfolio
orig_weights = value_weight_portfolio(market_caps)

print("\nOriginal portfolio weights")
print(orig_weights)

print("\nOriginal industry weights")
print(orig_weights.groupby(industry_map).sum())


# =================================================
# Industry hard cap with redistribution
# =================================================
def apply_industry_cap_with_redistribution(
    weights: pd.Series,
    industry_map: pd.Series,
    max_weight: float = 0.10,
) -> pd.Series:
    """
    Apply industry hard cap and redistribute excess weight
    proportionally to uncapped industries.
    """
    constrained = weights.copy()

    # Step 1: compute industry weights
    industry_weights = constrained.groupby(industry_map).sum()

    # Step 2: identify capped and uncapped industries
    capped = industry_weights[industry_weights > max_weight]
    uncapped = industry_weights[industry_weights <= max_weight]

    # Step 3: compute excess weight
    excess_weight = (capped - max_weight).sum()

    # Step 4: cap industries
    for industry in capped.index:
        scale = max_weight / industry_weights[industry]
        assets_in_industry = industry_map[industry_map == industry].index
        constrained.loc[assets_in_industry] *= scale

    # Step 5: redistribute excess to uncapped industries
    if excess_weight > 0 and not uncapped.empty:
        redistribution_scale = uncapped / uncapped.sum()
        for industry, share in redistribution_scale.items():
            assets_in_industry = industry_map[industry_map == industry].index
            constrained.loc[assets_in_industry] += (
                constrained.loc[assets_in_industry] / uncapped[industry]
            ) * (excess_weight * share)

    # Final safety normalization
    constrained /= constrained.sum()

    return constrained


# =================================================
# Apply upgraded constraint
# =================================================
constrained_weights = apply_industry_cap_with_redistribution(
    orig_weights,
    industry_map,
    max_weight=0.10
)

print("\nConstrained portfolio weights (with redistribution)")
print(constrained_weights)

print("\nIndustry weights (after redistribution)")
print(constrained_weights.groupby(industry_map).sum())