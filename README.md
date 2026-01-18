# Multi-Factor Portfolio Construction and Analysis

## Overview

This project develops a reproducible and interpretable framework for factor-based equity portfolio analysis.  
Rather than focusing on return prediction or trading optimization, the goal is to examine how factor signals,
portfolio weighting schemes, performance evaluation, attribution analysis, and risk constraints interact
within a coherent analytical pipeline.

The project emphasizes:
- Clear separation between factor construction, portfolio construction, and evaluation
- Explicit data tables and interpretable rules
- Awareness of methodological and feasibility boundaries

All results are generated through transparent calculations rather than black-box optimization.

---

## Methodology Overview

The project follows a structured workflow:

1. Construct factor signals from asset price data
2. Map factor signals to portfolio weights
3. Evaluate portfolio-level risk and return
4. Attribute portfolio returns to individual assets
5. Introduce and analyze industry concentration constraints

Each step is implemented as an independent, reusable module and validated through reproducible experiments.

---

## Step 1: Factor Construction

A vectorized momentum factor is implemented to generate cross-sectional signals from price data.
The factor function accepts a price matrix (time × assets) and returns a single-period cross-sectional
factor vector.

Key characteristics:
- Fully vectorized implementation (no explicit loops)
- Clean interface (DataFrame → Series)
- Verified through minimal reproducible tests

This step establishes a standardized signal input for portfolio construction.

---

## Step 2: Portfolio Construction

Based on factor signals and asset universes, two portfolio weighting schemes are implemented:

- Equal-weighted portfolio
- Value-weighted portfolio (based on market capitalization)

This step completes the mapping from factor signals to portfolio weights and establishes
a consistent portfolio construction layer.

---

## Step 3: Portfolio Performance Evaluation

Portfolio-level performance is evaluated using standard risk-adjusted metrics:

- Annualized return
- Annualized volatility
- Sharpe ratio
- Maximum drawdown

The evaluation is performed on toy return data to validate the correctness and consistency
of the performance calculation pipeline.

Results are summarized in structured data tables to enable direct comparison across
different portfolio configurations.

---

## Step 4: Asset-Level Return Attribution

To explain portfolio behavior ex post, an asset-level arithmetic return attribution
analysis is conducted.

Portfolio returns are decomposed into contributions from individual assets, allowing
for comparison of how different weighting schemes affect the sources of portfolio returns.

Key observations include:
- Asset return contributions may differ significantly from portfolio weight proportions
- Weighting schemes alter contribution shares even under identical asset returns

This step adds interpretability to portfolio-level performance results.

---

## Step 5: Industry Concentration Constraints

An industry concentration constraint (GICS-style) is introduced at the portfolio construction level,
with a maximum industry weight set to 10%.

In a simplified asset universe containing only two industries, the constraint is shown
to be mathematically infeasible, causing portfolio weights to collapse into passive
industry-level equalization.

This result highlights an important feasibility condition:
> Effective industry concentration constraints require sufficient industry diversification.

The analysis demonstrates not only how to implement such constraints, but also how to
diagnose and interpret their limitations.

---

## Key Takeaways

- A complete factor-based portfolio analysis pipeline can be constructed in a modular and interpretable way
- Portfolio behavior depends jointly on factor signals, weighting schemes, and structural constraints
- Attribution analysis is essential for understanding portfolio return sources
- Risk constraints must be evaluated for feasibility, not only for implementation correctness

---

## Scope and Limitations

This project focuses on analytical structure and interpretability rather than strategy optimization.
It does not attempt to:
- Validate factor profitability in real markets
- Perform backtesting with transaction costs or rebalancing
- Optimize portfolios under multiple competing objectives

These limitations are intentional and help keep the analysis focused and transparent.

---

## Repository Structure

- `src/factors.py` – factor construction (momentum)
- `src/portfolio.py` – portfolio weighting logic
- `src/performance.py` – portfolio performance metrics
- `src/test_*.py` – reproducible experiments and validation scripts
- `data/processed/` – generated performance and attribution tables