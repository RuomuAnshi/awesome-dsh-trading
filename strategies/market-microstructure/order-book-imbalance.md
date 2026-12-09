<sub>[Strategies](../README.md) › [⚡ Market microstructure & HFT](README.md)</sub>

# Order-flow / order-book imbalance

> **More buy pressure at the top of the book tends to precede upticks.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🔴 Advanced | Seconds | Futures, stocks, crypto | Ask DSH to build it ↓ |

## 💡 The idea in plain English

Compare how much size is waiting at the best bid versus the best ask, and how that changes from moment to moment. Short-term price changes are strongly related to this order-flow imbalance. It is the core input of many HFT and execution models.

## 🤔 Why might it work?

- Queues depleting on one side mean that side's price level is about to be consumed.

## 📐 The rules

1. Imbalance = (bid size − ask size) / (bid size + ask size), or order-flow imbalance from changes in queues.
2. Use it to skew quotes, time executions, or (with very low latency) take liquidity.

## 🗂️ Data you need

- Tick-level order-book data (crypto exchanges give it free via websockets)

## ⚠️ How it fails (read this twice)

- The signal decays in milliseconds; for most people it's an execution tool, not a standalone strategy.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/market-microstructure/order-book-imbalance.md` and teach me the "Order-flow / order-book imbalance" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/market-microstructure/order-book-imbalance.md` as the spec, write a complete, runnable Python backtest of "Order-flow / order-book imbalance" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Order-flow / order-book imbalance" strategy described in `strategies/market-microstructure/order-book-imbalance.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Order-flow / order-book imbalance" strategy (`strategies/market-microstructure/order-book-imbalance.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Order-book imbalance](https://hft.md/formulas/market-making/order-book-imbalance/)
- [Microprice](https://hft.md/formulas/market-making/microprice/)
- [Kyle's lambda](https://hft.md/formulas/market-making/kyle-lambda/)
- [Lesson 21 · High-frequency trading](https://hft.md/learn/hft/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Cont, R., Kukanov, A. & Stoikov, S. (2014). *The Price Impact of Order Book Events.* Journal of Financial Econometrics, 12(1).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Market making (Avellaneda–Stoikov)](market-making.md) · [Optimal execution (VWAP / implementation shortfall)](optimal-execution.md) · [Prediction-market mispricing](prediction-market-mispricing.md)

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
