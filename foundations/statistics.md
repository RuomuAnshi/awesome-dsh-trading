<sub>[Foundations](README.md)</sub>

# 📊 Statistics for traders

Statistics tells you whether your edge is real or luck, and how much data you need to know.

---

## Law of large numbers and the CLT

**Law of large numbers:** the average of many independent bets converges to the expected value. One great month tells you almost nothing; hundreds of trades start to.

**Central limit theorem:** averages of many random things are roughly normally distributed, which lets us build confidence intervals around a strategy's mean return.

📘 [Lesson 06 · LLN & CLT](https://hft.md/learn/lln-clt/) · [LLN formula](https://hft.md/formulas/probability/law-of-large-numbers/) · [CLT formula](https://hft.md/formulas/probability/central-limit-theorem/)

---

## Confidence intervals and t-statistics

The standard error of a mean shrinks with √n: SE = σ / √n.

For a strategy measured in years, a handy rule:

> **t-stat ≈ Sharpe ratio × √(number of years)**

| Annual Sharpe | Years for t = 2 | What that means |
|---|---|---|
| 2.0 | 1 | Strong edges show up fast |
| 1.0 | 4 | A good strategy needs years of evidence |
| 0.5 | 16 | Most published factors live here |
| 0.3 | 44 | You may never prove it from data alone |

So the time to “prove” an edge is roughly **(2 / Sharpe)² years**. A t-stat of 2 is the bare minimum, and after testing many ideas you need **more** (see multiple testing below).

📘 [Lesson 07 · Confidence intervals](https://hft.md/learn/confidence-intervals/) · [Standard error](https://hft.md/formulas/statistics/standard-error/) · [t-statistic](https://hft.md/formulas/statistics/t-statistic/) · [√n rule](https://hft.md/formulas/statistics/sqrt-n-rule/) · [p-value](https://hft.md/formulas/statistics/p-value/)

> 💬 **Paste into DSH:** My strategy has an annualised Sharpe of 0.8 over 6 years of daily data. Compute its approximate t-stat, a 95% confidence interval for the Sharpe, and explain whether I should trust it. Then explain how the answer changes if I tested 50 variations before picking this one.

---

## Multiple testing (the silent killer)

Test 20 random strategies and, on average, one will look “significant at 5%” by pure luck. Test 1,000 parameter combinations and the best will look brilliant. This is **data snooping**, and it's the #1 reason backtests fail live.

Defences:
- Decide the hypothesis **before** looking at results; write it down.
- Keep an untouched **hold-out** period; look at it once.
- Raise the bar: many researchers argue a new factor needs t > 3, not t > 2.
- Count every variation you tried and report it.

More: [backtesting pitfalls](../backtesting/pitfalls.md#5-data-snooping--p-hacking)

---

## Regression

**Intuition:** find the straight line that best explains Y from X. In trading, used to estimate beta, hedge ratios, factor exposures and alpha.

y = α + β·x + ε

- **β (beta):** sensitivity. Stock beta to the market, hedge ratio in pairs trading.
- **α (alpha):** what's left after accounting for exposures. A real “edge” shows up as positive α with a decent t-stat.
- **R²:** fraction of variance explained.

📘 [Lesson 10 · Regression](https://hft.md/learn/regression/) · [OLS slope](https://hft.md/formulas/regression/ols-slope/) · [R²](https://hft.md/formulas/regression/r-squared/) · [Lesson 13 · Econometrics](https://hft.md/learn/econometrics/)

> 💬 **Paste into DSH:** Write Python that regresses my strategy's daily returns on the S&P 500 (SPY) returns using statsmodels, reports alpha (annualised), beta, their t-stats and R², and explains in plain English whether the strategy has real alpha or is just leveraged market exposure.

---

**Next:** [⏱️ Time series →](time-series.md)

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
