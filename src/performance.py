import pandas as pd
import numpy as np


def annualized_return(returns: pd.Series, periods_per_year: int = 252) -> float:
    """
    Annualized return from periodic returns.
    """
    compounded = (1 + returns).prod()
    n_periods = returns.shape[0]
    return compounded ** (periods_per_year / n_periods) - 1


def annualized_volatility(returns: pd.Series, periods_per_year: int = 252) -> float:
    """
    Annualized volatility from periodic returns.
    """
    return returns.std() * np.sqrt(periods_per_year)


def sharpe_ratio(
    returns: pd.Series,
    risk_free_rate: float = 0.0,
    periods_per_year: int = 252,
) -> float:
    """
    Annualized Sharpe ratio.
    """
    excess_returns = returns - risk_free_rate / periods_per_year
    vol = annualized_volatility(excess_returns, periods_per_year)
    if vol == 0:
        return np.nan
    return annualized_return(excess_returns, periods_per_year) / vol


def max_drawdown(cumulative_returns: pd.Series) -> float:
    """
    Maximum drawdown from cumulative returns.
    """
    running_max = cumulative_returns.cummax()
    drawdown = cumulative_returns / running_max - 1.0
    return drawdown.min()