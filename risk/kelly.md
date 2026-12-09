<sub>[Risk](README.md)</sub>

# 🎯 The Kelly criterion

How much of your bankroll should you bet when you have an edge? Too little and you grow slowly; too much and you go broke even with an edge. Kelly is the size that maximises long-run growth.

## The formula

For a bet that wins b× your stake with probability p and loses your stake with probability q = 1 − p:

> **f\* = p − q / b**

For continuous returns with mean excess return μ and volatility σ:

> **f\* ≈ μ / σ²**   (and the growth-optimal portfolio's Sharpe-based version: leverage ≈ Sharpe / σ)

## Worked example

Win probability 55%, wins pay 1:1 (b = 1) → f\* = 0.55 − 0.45 / 1 = **10% of bankroll per bet**.

Strategy with 8% excess return and 16% volatility → f\* ≈ 0.08 / 0.16² = **3.1× leverage**. That number is exactly why full Kelly is dangerous.

## Why practitioners use half-Kelly (or less)

- **Your edge estimate is wrong.** Overestimate it and Kelly over-bets, which can be catastrophic. Under-betting only costs a bit of growth.
- **Drawdowns are huge.** At full Kelly there's roughly a 50% chance of halving your bankroll at some point.
- **Half-Kelly** keeps ~75% of the growth rate with far smaller drawdowns.

| Fraction of Kelly | Growth rate (vs full) | Volatility (vs full) |
|---|---|---|
| 0.25 | ~44% | 25% |
| 0.5 | ~75% | 50% |
| 1.0 | 100% | 100% |
| 2.0 | **0%** (growth gone) | 200% |

Betting **twice** Kelly gives zero long-run growth; beyond that, you go broke with certainty even with a positive edge.

📘 Interactive: [Lesson 20 · Kelly criterion (3D)](https://hft.md/learn/kelly/) · [Kelly formula](https://hft.md/formulas/risk/kelly-criterion/) · [Risk of ruin](https://hft.md/formulas/risk/risk-of-ruin/)

> 💬 **Paste into DSH:** Simulate the Kelly criterion for me in Python: a bet with 55% win probability at even odds, 1,000 bets, 2,000 simulated paths, for bet fractions of 0.25x, 0.5x, 1x and 2x Kelly. Plot median and 5th-percentile wealth, report the probability of a 50% drawdown for each, and explain the results in plain English.

## Where it shows up

- Sizing in [prediction markets](../onchain/prediction-markets.md) (fractional Kelly on your probability edge)
- Leverage decisions in [risk parity](../strategies/multi-asset/risk-parity.md)
- Interview classics: see the [hft.md question bank](https://hft.md/questions/)

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
