# Multi-Factor Portfolio Construction and Evaluation

## Overview

This project studies multi-factor equity portfolio construction and evaluation, with a focus on comparing equal-weighted and value-weighted allocation schemes.

Rather than building complex trading strategies, the goal is to analyze portfolio-level behavior, risk-adjusted performance, and factor contribution in a transparent and reproducible manner.

## Project Structure

- data/: raw and processed financial data
- src/data_loader.py: data acquisition and preprocessing
- src/factors.py: factor construction (e.g., momentum)
- src/portfolio.py: portfolio construction logic
- src/performance.py: performance and risk metrics
- notebooks/: exploratory analysis

## Planned Components

- Factor construction (momentum as baseline)
- Equal-weight vs value-weight portfolio comparison
- Portfolio performance evaluation (return, volatility, Sharpe, drawdown)
- Factor contribution analysis