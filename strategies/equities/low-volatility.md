<sub>[Strategies](../README.md) › [📊 Equities](README.md)</sub>

# Low-volatility anomaly

> **Boring, calm stocks have delivered about the same return as wild ones, with less risk.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟢 Beginner | Monthly | Stocks | [`code/strategies/low_volatility.py`](../../code/strategies/low_volatility.py) |

## 💡 The idea in plain English

Textbook finance says riskier stocks should pay more. In practice the calmest stocks have earned similar or better returns than the most volatile ones, so their return per unit of risk is much higher.

## 🤔 Why might it work?

- Many investors can't use leverage, so they buy high-volatility stocks to get more upside, which bids them up.
- Fund managers judged against an index prefer exciting stocks.
- People like lottery-like payoffs.

## 📐 The rules

1. Each month, measure each stock's volatility over the past year.
2. Hold the 30% least volatile, equal weight (or inverse-volatility weight).
3. Compare Sharpe ratio and drawdowns, not just raw return.

## 🗂️ Data you need

- Daily prices for a broad universe

## ⚠️ How it fails (read this twice)

- The portfolio drifts into a few sectors (utilities, staples) and becomes a hidden interest-rate bet.
- It lags badly in sharp bull runs led by high-flyers.

## 🧪 Run it yourself

```bash
# from the repo root
pip install -r code/requirements.txt
python code/strategies/low_volatility.py            # real data from Yahoo Finance
python code/strategies/low_volatility.py --synthetic # offline, random data (a good strategy should NOT shine here)
python code/strategies/low_volatility.py --plot      # save an equity curve PNG
```

> 💬 **Paste into DSH:** Run `python code/strategies/low_volatility.py --synthetic`, then read strategies/equities/low-volatility.md and explain the output table to me. Then suggest one honest robustness test, implement it, and run it.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/equities/low-volatility.md` and teach me the "Low-volatility anomaly" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/equities/low-volatility.md` as the spec, write a complete, runnable Python backtest of "Low-volatility anomaly" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Low-volatility anomaly" strategy described in `strategies/equities/low-volatility.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Low-volatility anomaly" strategy (`strategies/equities/low-volatility.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [EWMA volatility](https://hft.md/formulas/time-series/ewma-volatility/)
- [Sharpe ratio](https://hft.md/formulas/risk/sharpe-ratio/)
- [Minimum variance](https://hft.md/formulas/risk/minimum-variance/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Ang, A., Hodrick, R., Xing, Y. & Zhang, X. (2006). *The Cross-Section of Volatility and Expected Returns.* Journal of Finance, 61(1). See also Baker, Bradley & Wurgler (2011), Financial Analysts Journal.

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Cross-sectional momentum](cross-sectional-momentum.md) · [Short-term reversal](short-term-reversal.md) · [Value (book-to-market)](value-book-to-market.md) · [Size (small-cap premium)](size-small-caps.md) · [Betting against beta](betting-against-beta.md) · [Quality / gross profitability](quality-profitability.md) · [Piotroski F-score](piotroski-f-score.md) · [Accrual anomaly](accrual-anomaly.md) · [Asset-growth effect](asset-growth.md) · [52-week-high momentum](52-week-high.md) · [Post-earnings announcement drift (PEAD)](post-earnings-drift.md) · [Earnings-announcement premium](earnings-announcement-premium.md) · [Residual momentum](residual-momentum.md) · [Industry / sector momentum](industry-momentum.md) · [Turn-of-the-month effect](turn-of-the-month.md) · [Overnight vs intraday returns](overnight-vs-intraday.md) · [Pairs trading](pairs-trading.md) · [Statistical arbitrage with PCA](pca-statistical-arbitrage.md) · [Short-interest signal](short-interest.md)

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
