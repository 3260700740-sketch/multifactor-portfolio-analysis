import pandas as pd


def equal_weight_portfolio(assets: list[str]) -> pd.Series:
    """
    Construct an equal-weight portfolio.

    Parameters
    ----------
    assets : list[str]
        List of asset tickers.

    Returns
    -------
    pd.Series
        Portfolio weights that sum to 1.
    """
    n = len(assets)
    weights = pd.Series(1.0 / n, index=assets)
    return weights


def value_weight_portfolio(market_caps: pd.Series) -> pd.Series:
    """
    Construct a value-weighted portfolio.

    Parameters
    ----------
    market_caps : pd.Series
        Market capitalization for each asset (index = tickers).

    Returns
    -------
    pd.Series
        Portfolio weights that sum to 1.
    """
    weights = market_caps / market_caps.sum()
    return weights