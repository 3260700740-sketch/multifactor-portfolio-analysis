# multi-factor-portfolio-practice

A practice-oriented exercise implementing and inspecting basic components of a factor-based portfolio analysis workflow.

---

## Overview

This repository contains a practice-oriented implementation of a simple factor-based portfolio analysis pipeline.  
The goal of the project is not to develop or validate an investable strategy, but to gain hands-on understanding of how factor signals, portfolio weighting rules, performance metrics, attribution analysis, and basic constraints interact in a controlled analytical setting.

The emphasis is on correctness, interpretability, and modular structure rather than optimization or predictive performance.

---

## End-to-End Workflow and Observations

This project walks through a complete factor-based portfolio analysis workflow, from signal construction to portfolio evaluation and interpretation.

First, a simple cross-sectional momentum factor is constructed using vectorized operations. The factor maps a price matrix to a single-period signal and serves as a standardized input for subsequent portfolio construction.

Next, factor signals are translated into portfolio weights using two basic schemes: equal weighting and market-cap weighting. This step illustrates how different weighting rules map identical signals into different portfolio compositions.

Portfolio performance metrics—including annualized return, volatility, Sharpe ratio, and maximum drawdown—are then computed on toy return data. The purpose of this step is to verify the correctness and internal consistency of the performance evaluation pipeline rather than to assess real-world profitability.

To improve interpretability, portfolio returns are decomposed into asset-level contributions. This attribution analysis highlights that asset contribution shares can differ substantially from portfolio weights, even when underlying asset returns are identical.

Finally, a simple industry concentration constraint is introduced at the portfolio construction stage. In a highly simplified asset universe with limited industry diversity, the constraint is shown to be infeasible, causing portfolio weights to collapse into a degenerate industry-balanced solution. This outcome illustrates an important practical consideration: structural constraints must be evaluated for feasibility, not only for implementation correctness.

Taken together, the results demonstrate how factor signals, weighting schemes, attribution logic, and constraints jointly shape portfolio behavior within a controlled analytical setting.

---

## Scope and Limitations

- The analysis is illustrative and based on toy data and small asset universes.
- No transaction costs, rebalancing over time, or realistic backtesting assumptions are considered.
- No claims are made regarding factor profitability, persistence, or real-world applicability.

These limitations are intentional and help keep the focus on analytical structure and interpretability.

---

## Repository Structure

- `src/factors.py`  
  Implements a simple cross-sectional momentum factor using vectorized operations.

- `src/portfolio.py`  
  Contains portfolio weighting logic, including equal-weighted and market-cap-weighted constructions.

- `src/performance.py`  
  Implements portfolio-level performance metrics such as annualized return, volatility, Sharpe ratio, and maximum drawdown.

- `src/attribution.py`  
  Performs asset-level arithmetic return attribution to decompose portfolio returns into individual contributions.

- `src/constraints.py`  
  Illustrates the implementation and feasibility of a basic industry concentration constraint.

- `src/test_*.py`  
  Small reproducible scripts used to validate each analytical component.

- `data/processed/`  
  Generated tables used in the analysis.

---

## Notes

This project is intended as a learning exercise focused on understanding the mechanics and limitations of basic factor-based portfolio analysis components, rather than as a research or trading study.
