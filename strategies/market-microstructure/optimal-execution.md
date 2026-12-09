<sub>[Strategies](../README.md) › [⚡ Market microstructure & HFT](README.md)</sub>

# Optimal execution (VWAP / implementation shortfall)

> **How to buy a big position without moving the price against yourself.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟡 Intermediate | Minutes to days | Any | Ask DSH to build it ↓ |

## 💡 The idea in plain English

Every strategy eventually has to trade. Splitting a large order over time reduces market impact but exposes you to price drift. Execution algorithms balance the two, for example by trading in line with volume (VWAP) or minimising the gap between decision price and fill price (implementation shortfall).

## 🤔 Why might it work?

- Impact roughly grows with the square root of trade size relative to daily volume, so patience pays up to a point.

## 📐 The rules

1. Estimate impact with the square-root law: cost ≈ σ·√(Q/V).
2. VWAP: slice the order in proportion to the typical intraday volume curve.
3. Measure every fill against the arrival price and keep a log.

## 🗂️ Data you need

- Intraday volume profiles, your own fills

## ⚠️ How it fails (read this twice)

- Backtests that assume you trade at the close price with zero impact are fantasy at size.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/market-microstructure/optimal-execution.md` and teach me the "Optimal execution (VWAP / implementation shortfall)" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/market-microstructure/optimal-execution.md` as the spec, write a complete, runnable Python backtest of "Optimal execution (VWAP / implementation shortfall)" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Optimal execution (VWAP / implementation shortfall)" strategy described in `strategies/market-microstructure/optimal-execution.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Optimal execution (VWAP / implementation shortfall)" strategy (`strategies/market-microstructure/optimal-execution.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Square-root impact](https://hft.md/formulas/market-making/square-root-impact/)
- [VWAP](https://hft.md/formulas/market-making/vwap/)
- [Implementation shortfall](https://hft.md/formulas/market-making/implementation-shortfall/)
- [Kyle's lambda](https://hft.md/formulas/market-making/kyle-lambda/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Almgren, R. & Chriss, N. (2001). *Optimal Execution of Portfolio Transactions.* Journal of Risk, 3(2).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Market making (Avellaneda–Stoikov)](market-making.md) · [Order-flow / order-book imbalance](order-book-imbalance.md) · [Prediction-market mispricing](prediction-market-mispricing.md)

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
