<sub>[Strategies](../README.md) › [🪙 Crypto](README.md)</sub>

# Crypto factors (size, momentum)

> **Small coins and recent winners have earned premia in the cross-section of crypto.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟡 Intermediate | Weekly | Top ~100 coins | Ask DSH to build it ↓ |

## 💡 The idea in plain English

Just like stocks, a cross-section of coins can be sorted into portfolios. Research found three factors (market, size and momentum) explain much of the variation in coin returns.

## 🤔 Why might it work?

- Liquidity and attention effects; small coins are riskier and harder to arbitrage.

## 📐 The rules

1. Weekly: rank coins by market cap (size) and past 1–4 week return (momentum).
2. Long small/winners, short large/losers (where shorting is available via perps).

## 🗂️ Data you need

- Daily prices and market caps (CoinGecko is free and keyless)

## ⚠️ How it fails (read this twice)

- Survivorship bias is extreme: thousands of dead coins vanish from today's lists.
- Very illiquid tails; tiny coins can't be traded at backtest prices.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/crypto/crypto-cross-sectional-factors.md` and teach me the "Crypto factors (size, momentum)" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/crypto/crypto-cross-sectional-factors.md` as the spec, write a complete, runnable Python backtest of "Crypto factors (size, momentum)" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Crypto factors (size, momentum)" strategy described in `strategies/crypto/crypto-cross-sectional-factors.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Crypto factors (size, momentum)" strategy (`strategies/crypto/crypto-cross-sectional-factors.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Lesson 10 · Regression](https://hft.md/learn/regression/)
- [Lesson 12 · PCA](https://hft.md/learn/pca/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Liu, Y., Tsyvinski, A. & Wu, X. (2022). *Common Risk Factors in Cryptocurrency.* Journal of Finance, 77(2).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Crypto trend following](crypto-trend-following.md) · [Funding-rate carry / cash-and-carry basis](funding-rate-basis.md)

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
