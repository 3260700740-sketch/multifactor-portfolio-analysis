import pandas as pd


def momentum_factor(price_df: pd.DataFrame, lookback: int = 252) -> pd.Series:
    """
    Compute momentum factor as past cumulative return.

    Parameters
    ----------
    price_df : pd.DataFrame
        Price data with dates as index and tickers as columns.
    lookback : int
        Lookback window in trading days.

    Returns
    -------
    pd.Series
        Momentum score for each asset.
    """
    returns = price_df.pct_change()
    momentum = (1 + returns).rolling(lookback).apply(
        lambda x: (x + 1).prod() - 1,
        raw=False
    )

    return momentum.iloc[-1]