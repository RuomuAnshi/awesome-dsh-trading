<sub>[Strategies](../README.md) › [🪙 Crypto](README.md)</sub>

# Funding-rate carry / cash-and-carry basis

> **Hold spot, short the perpetual, collect funding.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟡 Intermediate | Days to months | BTC, ETH perps & spot | Ask DSH to build it ↓ |

## 💡 The idea in plain English

Perpetual futures pay a 'funding rate' between longs and shorts every few hours to keep their price near spot. In bullish markets longs usually pay shorts. Buying spot and shorting the same amount of perp leaves you market-neutral and collecting funding.

## 🤔 Why might it work?

- Leveraged long demand from speculators exceeds short supply; arbitrageurs get paid to close the gap.

## 📐 The rules

1. Track annualised funding across venues.
2. When funding is comfortably positive: long spot, short an equal amount of perp.
3. Exit when funding turns negative or the basis collapses; keep margin buffers large.

## 🗂️ Data you need

- Funding-rate history and spot/perp prices (exchange APIs, CCXT)

## ⚠️ How it fails (read this twice)

- Exchange/counterparty risk (FTX 2022).
- Funding can flip negative quickly.
- Liquidation of the short leg in a squeeze if under-margined.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/crypto/funding-rate-basis.md` and teach me the "Funding-rate carry / cash-and-carry basis" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/crypto/funding-rate-basis.md` as the spec, write a complete, runnable Python backtest of "Funding-rate carry / cash-and-carry basis" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Funding-rate carry / cash-and-carry basis" strategy described in `strategies/crypto/funding-rate-basis.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Funding-rate carry / cash-and-carry basis" strategy (`strategies/crypto/funding-rate-basis.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Forward price](https://hft.md/formulas/options/forward-price/)
- [Risk of ruin](https://hft.md/formulas/risk/risk-of-ruin/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

He, S., Manela, A., Ross, O. & von Wachter, V. (2022). *Fundamentals of Perpetual Futures.* Working paper (arXiv).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Crypto trend following](crypto-trend-following.md) · [Crypto factors (size, momentum)](crypto-cross-sectional-factors.md)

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
