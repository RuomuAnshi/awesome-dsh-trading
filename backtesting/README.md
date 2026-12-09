# 🧯 Backtesting without lying to yourself

A backtest is a simulation of what *would* have happened. It is the most useful and the most dangerous tool in quant trading: useful because it's fast and cheap, dangerous because it's very easy to build one that looks amazing and means nothing.

| Page | What you'll learn |
|---|---|
| [⚠️ The 12 pitfalls](pitfalls.md) | Every common way backtests lie, and the fix for each |
| [📏 Metrics that matter](metrics.md) | Sharpe, drawdown, turnover, t-stat, and which to ignore |
| [✅ Pre-flight checklist](checklist.md) | 25 checks before you trust a result |

## The three golden rules

1. **Only use information you'd have had at the time.** Signals on day *t* trade on day *t+1*. Fundamentals are used from their publication date. Index members as they were *then*.
2. **Pay realistic costs.** Commissions, spreads, slippage, borrow fees, funding. If the edge disappears at 2× your cost estimate, you don't have an edge.
3. **Test once on data you never touched.** Keep a hold-out; look at it only when the strategy is final.

All 13 scripts in [`code/`](../code/README.md) follow these rules by default: next-bar execution, a cost on every trade, and stats printed for the full sample **and** an untouched last-30% hold-out.

## DSH as your skeptic

> 💬 **Paste into DSH:** Act as the head of risk at a quant fund reviewing a junior's backtest. I will paste code and results. Check for: look-ahead bias, survivorship bias, unrealistic fills, missing or too-low costs, data-snooping (how many variants were tried?), too-short samples, regime dependence and capacity. Give a verdict (pass / fix / reject) and the 3 most important tests to run next. Wait for me to paste.

Prefer it automated? The same review runs in-session as the [`critique` skill](../.dsh/skills/critique/SKILL.md), and the rest of the loop is repo-local:

- [`backtest` skill](../.dsh/skills/backtest/SKILL.md): spec, next-bar fills, costs, hold-out and a written verdict
- [Walk-forward workflow](../dsh/workflows.md): parameters chosen on the past only
- [`code/qtlib.py`](../code/qtlib.py): enforces `lag=1` and charges costs on every trade, so look-ahead and free trading cannot sneak in

See the [DSH workflows](../dsh/workflows.md) for how they fit together.

## Learn the statistics behind it

- [Statistics for traders](../foundations/statistics.md): t-stats, confidence intervals, multiple testing
- hft.md: [Lesson 07 · Confidence intervals](https://hft.md/learn/confidence-intervals/) · [Lesson 09 · Bias–variance](https://hft.md/learn/bias-variance/) · [Sharpe ratio](https://hft.md/formulas/risk/sharpe-ratio/) · [Max drawdown](https://hft.md/formulas/risk/max-drawdown/)

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
