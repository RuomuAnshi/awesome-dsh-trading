<sub>[Strategies](../README.md) › [💱 Currencies](README.md)</sub>

# FX carry trade

> **Borrow in low-interest currencies, invest in high-interest ones.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟢 Beginner | Monthly | Currency forwards | Ask DSH to build it ↓ |

## 💡 The idea in plain English

Theory says high-interest currencies should depreciate enough to cancel their interest advantage. In practice, on average, they haven't. The carry trade borrows yen or Swiss francs and invests in higher-yielding currencies to collect the difference.

## 🤔 Why might it work?

- Compensation for crash risk: carry trades lose a lot, all at once, when markets panic and money rushes back to 'safe-haven' currencies.

## 📐 The rules

1. Rank currencies by their interest rate (or forward discount).
2. Long the top 3, short the bottom 3, rebalance monthly.

## 🗂️ Data you need

- Interest rates or forward points for G10 currencies
- Spot FX rates

## ⚠️ How it fails (read this twice)

- “Picking up pennies in front of a steamroller”: 2008 wiped out years of carry gains.
- Pair with a trend or volatility filter to reduce crash exposure.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/currencies/fx-carry.md` and teach me the "FX carry trade" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/currencies/fx-carry.md` as the spec, write a complete, runnable Python backtest of "FX carry trade" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "FX carry trade" strategy described in `strategies/currencies/fx-carry.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "FX carry trade" strategy (`strategies/currencies/fx-carry.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Forward price](https://hft.md/formulas/options/forward-price/)
- [Expected shortfall](https://hft.md/formulas/risk/expected-shortfall/)
- [How elite funds survive a crash](https://hft.md/crash/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Lustig, H., Roussanov, N. & Verdelhan, A. (2011). *Common Risk Factors in Currency Markets.* Review of Financial Studies, 24(11).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Dollar carry](dollar-carry.md) · [Currency momentum](currency-momentum.md) · [Currency value (PPP)](currency-value.md)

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
