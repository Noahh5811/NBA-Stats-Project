# NBA Playoffs vs. Regular Season: A Statistical Analysis
Statistical Analysis of the NBA Playoffs vs The Regular Season. Looking at which metrics of basketball over the past 5 seasons statistically make the playoffs more exciting than the regular season.

**Tools:** Python (pandas, Matplotlib), Excel · **Methods:** two-proportion z-tests, paired t-tests, linear regression, 95% confidence intervals

---

## The Question

Everyone assumes playoff basketball is more clutch, more physical, and more defensively intense than the regular season. This project puts five common assumptions to a statistical test to see which ones actually hold up.

## Data

Regular-season and playoff data from the 2021–2025 seasons, covering clutch-game frequency, team defensive ratings, player usage and offensive efficiency, and foul rates.
Data collected from www.nba.com/stats and basketball-reference.com 

## Methods & Findings

Each claim was framed as a formal hypothesis test.

### 1. Are clutch games more frequent in the playoffs?
A game is "clutch" if the score was ever within 5 points in the final 5 minutes. Tested with a two-proportion z-test.

| | Value |
|---|---|
| Hypotheses | H₀: p₁ = p₂  vs.  Hₐ: p₂ > p₁ |
| Proportions | p₁ = 0.40 (regular), p₂ = 0.43 (playoffs) |
| Test statistic | Z = 0.56 (critical Z = 1.645) |
| 95% CI on the difference | [−7.5%, +13.5%] (contains 0) |
| **Result** | **Fail to reject H₀ — no significant difference** |

Clutch games are *not* statistically more frequent in the playoffs, despite the popular perception.

### 2. Does defensive efficiency change in the playoffs?
Points allowed per game, tested with a paired two-sample t-test.

| | Value |
|---|---|
| Hypotheses | H₀: μ_RS = μ_PO  vs.  Hₐ: μ_RS ≠ μ_PO |
| Test statistic | t = 2.81 (critical t = 2.776) |
| **Result** | **Reject H₀ — significant difference** |

Teams post **worse defensive ratings in the playoffs** than in the regular season 

### 3. Do technical and flagrant fouls increase in the playoffs?
Comparison of mean proportions.

| | Value |
|---|---|
| Test statistic | t = 2.72 (critical t = 2.776) |
| 95% CI | [−0.005, 0.461] (barely contains 0) |
| **Result** | **Fail to reject H₀ — no significant difference** |

The confidence interval only just includes zero, so there's a hint of an effect, but not enough evidence to confirm it.

### 4. Player usage vs. offensive efficiency
Linear regression of offensive rating (per 100 possessions) on change in usage rate:

> **ŷ = −3.98 + 0.71x**

Playoff conditions drag down efficiency at baseline, but players who increase their usage partially offset that drop.

### 5. Do fouls rise as a playoff series progresses?
Linear regression of total fouls on game number within a series, tested for a positive slope (H₀: β₁ = 0 vs. Hₐ: β₁ > 0, p < 0.10). Only **2 of 5** series were significant, so the trend is **not supported**. The 2024 Celtics–Mavericks series fit its regression line most closely.

## Summary of Results

| Claim tested | Verdict |
|---|---|
| More clutch games in playoffs | ❌ Not supported |
| Worse defensive efficiency in playoffs | ✅ Supported |
| More techs/flagrants in playoffs | ❌ Not supported |
| Higher usage offsets efficiency drop | ✅ Supported |
| Fouls rise across a series | ❌ Not supported |


## Limitations & What I'd Do Differently

This analysis used a deliberately small window — the last five seasons, and for the player-level tests, the star players on recent championship teams. That was enough to apply the methods to real data, but the small samples limit statistical power and make a few borderline results (like the foul-rate test) hard to call. With access to 20–30 seasons of data, the same tests would be far more conclusive.

