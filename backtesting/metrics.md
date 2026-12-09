<sub>[Backtesting](README.md)</sub>

# 📏 Metrics that matter

| Metric | Formula / meaning | Good to know | Learn |
|---|---|---|---|
| **CAGR** | (final / start)^(1/years) − 1 | Ignores risk. Never use alone | [Compound growth](https://hft.md/formulas/mental-math/compound-growth/) |
| **Volatility** | std(daily returns) × √252 | The default risk unit | [Volatility scaling](https://hft.md/formulas/time-series/volatility-scaling/) |
| **Sharpe ratio** | mean excess return / volatility (annualised) | 0.5 decent, 1.0 very good, > 2 suspicious for daily strategies | [Sharpe](https://hft.md/formulas/risk/sharpe-ratio/) |
| **Sortino ratio** | like Sharpe but only downside volatility | Useful for skewed strategies | [Sortino](https://hft.md/formulas/risk/sortino-ratio/) |
| **t-stat** | ≈ Sharpe × √years | < 2 = could easily be luck | [t-statistic](https://hft.md/formulas/statistics/t-statistic/) |
| **Max drawdown** | worst peak-to-trough fall | Ask: would I really have held through this? | [Max drawdown](https://hft.md/formulas/risk/max-drawdown/) |
| **Time under water** | longest time below a previous peak | Often matters more emotionally than depth | — |
| **Calmar ratio** | CAGR ÷ size of max drawdown | Return per unit of pain | — |
| **Turnover** | sum of absolute weight changes per year | Drives costs. 10× turnover at 10 bps = 1%/yr | — |
| **Hit rate & payoff** | % winning trades, avg win / avg loss | Meaningless separately; combine into expectancy | [Breakeven win rate](https://hft.md/formulas/mental-math/breakeven-win-rate/) |
| **Beta / alpha** | regression on the market | Is it skill or just market exposure? | [Beta](https://hft.md/formulas/risk/beta/) · [CAPM](https://hft.md/formulas/risk/capm/) |
| **VaR / Expected shortfall** | loss at the 95/99% tail; average loss beyond it | ES is better for fat tails | [VaR](https://hft.md/formulas/risk/value-at-risk/) · [ES](https://hft.md/formulas/risk/expected-shortfall/) |
| **Skewness** | asymmetry of returns | Negative skew = small gains, rare big losses (short vol, carry) | — |

## Reading a results table

The scripts in [`code/`](../code/README.md) print a table like this one (illustrative numbers):

```
                                 years  CAGR %  Vol %  Sharpe  t-stat  MaxDD %  Hit rate %
strategy (net, full)              20.7    7.96  14.22    0.61    2.77   -37.40        51.0
strategy (net, last 30%)           6.2    9.48  14.23    0.71    1.76   -27.00        53.2
strategy (gross, full)            20.7    8.41  14.22    0.64    2.92   -36.90        51.0
benchmark (full)                  20.7    6.10  18.90    0.40    1.82   -55.20        52.4
```

Questions to ask:
1. Is **net** much worse than **gross**? → cost-sensitive.
2. Does the **hold-out** look like the full sample? → if much worse, likely overfit.
3. Is the **t-stat** above 2 (ideally 3)? → otherwise, could be luck.
4. Is the **drawdown** something you'd survive emotionally and financially?
5. Does it beat the **benchmark** on Sharpe, not just CAGR?

> 💬 **Paste into DSH:** I'll paste a backtest results table with CAGR, volatility, Sharpe, t-stat, max drawdown and hit rate for the full sample, a 30% hold-out, gross returns and a benchmark. Interpret it like a portfolio manager: is it cost-sensitive, overfit, statistically meaningful, survivable, and better than the benchmark? End with a one-line verdict. Wait for me to paste.

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
