<sub>[Foundations](README.md)</sub>

# 🎲 Probability for traders

Trading is making repeated bets under uncertainty. Probability is the language of that.

---

## Bayes' theorem

**Intuition:** update your belief when new evidence arrives, in proportion to how surprising that evidence would be if you were wrong.

P(A | B) = P(B | A) · P(A) / P(B)

**Why a trader cares:** a backtest that “works” is evidence, but if 95% of the ideas you test are worthless, most of the ones that pass are still worthless (the base-rate problem). Bayes also underpins prediction-market trading and updating forecasts after data releases.

**Worked example:** 1 in 20 strategy ideas has a real edge. Your test passes real edges 80% of the time and passes fake ones 10% of the time. If a strategy passes, the chance it's real is 0.05·0.8 / (0.05·0.8 + 0.95·0.1) ≈ **30%**. Most “winning” backtests are still false positives.

📘 [Lesson 01 · Bayes (3D)](https://hft.md/learn/bayes/) · [Conditional probability](https://hft.md/formulas/probability/conditional-probability/) · [Bayes formula](https://hft.md/formulas/probability/bayes-theorem/)

> 💬 **Paste into DSH:** Explain Bayes' theorem using the example of testing trading strategies where only 5% of ideas have a real edge. Then give me 3 practice problems about base rates in trading, one at a time.

---

## Expected value

**Intuition:** the long-run average result per bet.

E[X] = Σ pᵢ · xᵢ

**Why a trader cares:** a trade with a 40% win rate can be great if wins are 3× losses; a 90% win rate can be terrible if the 10% losses are huge. Always compute EV **after costs**.

**Worked example:** win 40% of the time +$300, lose 60% of the time −$100, cost $10 per trade → EV = 0.4·300 − 0.6·100 − 10 = **+$50**.

📘 [Lesson 02 · Expected value](https://hft.md/learn/expectation/) · [Linearity of expectation](https://hft.md/formulas/probability/linearity-of-expectation/) · [Breakeven win rate](https://hft.md/formulas/mental-math/breakeven-win-rate/)

---

## Variance and volatility

**Intuition:** variance measures how much results scatter around the average; volatility (σ) is its square root, in the same units as returns.

Var(X) = E[(X − μ)²],  σ_annual ≈ σ_daily · √252

**Why a trader cares:** volatility is the default unit of risk. It drives position sizing, Sharpe ratios and option prices. And because σ grows with √time, short-term results are dominated by noise.

📘 [Lesson 03 · Variance](https://hft.md/learn/variance/) · [Variance of a sum](https://hft.md/formulas/probability/variance-of-sum/) · [Volatility scaling](https://hft.md/formulas/time-series/volatility-scaling/)

---

## Distributions and fat tails

**Intuition:** a distribution describes how likely each outcome is. Market returns look roughly bell-shaped but have **fat tails**: extreme days happen far more often than a normal distribution predicts.

**Why a trader cares:** under a normal distribution a −20% day for the S&P 500 (October 1987) should essentially never happen. It did. Risk models that assume normality underestimate crashes; use [expected shortfall](https://hft.md/formulas/risk/expected-shortfall/), stress tests and position limits.

📘 [Lesson 04 · Distributions](https://hft.md/learn/distributions/) · [Normal](https://hft.md/formulas/distributions/normal-distribution/) · [Log-normal](https://hft.md/formulas/distributions/log-normal/) · [Student-t](https://hft.md/formulas/distributions/student-t/)

> 💬 **Paste into DSH:** Using Python, download 20 years of SPY daily returns, fit a normal distribution and compare how many days beyond 4 standard deviations the normal predicts vs what actually happened. Explain what this means for risk management.

---

## Correlation

**Intuition:** do two things tend to move together? +1 = lockstep, 0 = unrelated, −1 = opposite.

ρ = Cov(X, Y) / (σₓ · σᵧ)

**Why a trader cares:** diversification only works with low correlation, and correlations **jump toward 1 in crashes**, exactly when you need diversification most. Pairs trading, risk parity and dispersion trading are all correlation trades.

📘 [Lesson 05 · Correlation](https://hft.md/learn/correlation/) · [Covariance](https://hft.md/formulas/probability/covariance/) · [Portfolio variance](https://hft.md/formulas/risk/portfolio-variance/)

---

## Practice

- 🎯 Real interview problems: [hft.md question bank](https://hft.md/questions/)
- 🧠 Mental maths drills: [hft.md mental-math formulas](https://hft.md/formulas/mental-math/)

> 💬 **Paste into DSH:** Give me 8 probability brain-teasers of the kind asked in quant trading interviews (dice, coins, expected value, conditional probability), from easy to hard. One at a time; give hints if I'm stuck, then the full solution with intuition.

**Next:** [📊 Statistics →](statistics.md)

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
