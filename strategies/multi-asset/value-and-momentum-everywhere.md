<sub>[Strategies](../README.md) › [🌍 Multi-asset](README.md)</sub>

# Value + momentum everywhere

> **Combine cheapness and trend in every asset class; they hedge each other.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟡 Intermediate | Monthly | Stocks, countries, bonds, FX, commodities | Ask DSH to build it ↓ |

## 💡 The idea in plain English

Value and momentum both earn premia in many asset classes, and they're negatively correlated: when one has a bad year, the other often has a good one. A 50/50 combination is much smoother than either alone.

## 🤔 Why might it work?

- Value buys what's cheap after falling; momentum buys what's rising. They are natural opposites, so they diversify.

## 📐 The rules

1. For each asset class define value (e.g. book/price for stocks, 5-year reversal for commodities/FX, real yield for bonds) and momentum (12-1 return).
2. Build long–short portfolios for each, then combine 50/50 within and across asset classes, scaled to equal risk.

## 🗂️ Data you need

- Prices plus a value measure for each asset class

## ⚠️ How it fails (read this twice)

- Many design choices → many hidden degrees of freedom; set them up front.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/multi-asset/value-and-momentum-everywhere.md` and teach me the "Value + momentum everywhere" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/multi-asset/value-and-momentum-everywhere.md` as the spec, write a complete, runnable Python backtest of "Value + momentum everywhere" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Value + momentum everywhere" strategy described in `strategies/multi-asset/value-and-momentum-everywhere.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Value + momentum everywhere" strategy (`strategies/multi-asset/value-and-momentum-everywhere.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Lesson 05 · Correlation](https://hft.md/learn/correlation/)
- [Diversification](https://hft.md/formulas/risk/diversification/)
- [Portfolio variance](https://hft.md/formulas/risk/portfolio-variance/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Asness, C. S., Moskowitz, T. J. & Pedersen, L. H. (2013). *Value and Momentum Everywhere.* Journal of Finance, 68(3).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Time-series momentum (trend following)](time-series-momentum.md) · [Trend-filter asset allocation (10-month SMA)](trend-filter-asset-allocation.md) · [Dual momentum](dual-momentum.md) · [Risk parity](risk-parity.md) · [Volatility-managed portfolios](volatility-targeting.md) · [Halloween effect (“Sell in May”)](halloween-sell-in-may.md)

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../../dsh/README.md)**

> [!CAUTION]
> Educational content, not financial advice. Past performance in papers and backtests does not guarantee future results. Paper-trade first.

---

<div align="center">

**[🗺️ Learning map](../../learning-map/README.md)** · **[🏠 Home](../../README.md)** · **[📈 Strategies](../../strategies/README.md)** · **[🤖 DSH for trading](../../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
