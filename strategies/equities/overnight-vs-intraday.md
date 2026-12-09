<sub>[Strategies](../README.md) › [📊 Equities](README.md)</sub>

# Overnight vs intraday returns

> **Where in the day do stock returns actually come from?**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟡 Intermediate | Daily | Indices, stocks | [`code/strategies/overnight_vs_intraday.py`](../../code/strategies/overnight_vs_intraday.py) |

## 💡 The idea in plain English

Split each day's return into the part earned overnight (close → next open) and the part earned during trading hours (open → close). For many markets the overnight part has carried most of the long-run gains. This is more a research lens than a ready strategy.

## 🤔 Why might it work?

- Different investor types dominate each session (e.g. institutions trade near the close, retail near the open), creating a “tug of war”.
- Holding risk overnight, when you can't trade, may demand a premium.

## 📐 The rules

1. Compute overnight = open_t / close_{t-1} − 1 and intraday = close_t / open_t − 1.
2. Compare cumulative returns, Sharpe and drawdowns of each leg.
3. If you trade it, include two spreads per day and test on the instrument you'd actually use.

## 🗂️ Data you need

- Daily open and close prices

## ⚠️ How it fails (read this twice)

- Costs: two trades a day destroy most retail implementations.
- Adjusted prices on free data sources can distort opens around dividends.

## 🧪 Run it yourself

```bash
# from the repo root
pip install -r code/requirements.txt
python code/strategies/overnight_vs_intraday.py            # real data from Yahoo Finance
python code/strategies/overnight_vs_intraday.py --synthetic # offline, random data (a good strategy should NOT shine here)
python code/strategies/overnight_vs_intraday.py --plot      # save an equity curve PNG
```

> 💬 **Paste into DSH:** Run `python code/strategies/overnight_vs_intraday.py --synthetic`, then read strategies/equities/overnight-vs-intraday.md and explain the output table to me. Then suggest one honest robustness test, implement it, and run it.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/equities/overnight-vs-intraday.md` and teach me the "Overnight vs intraday returns" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/equities/overnight-vs-intraday.md` as the spec, write a complete, runnable Python backtest of "Overnight vs intraday returns" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Overnight vs intraday returns" strategy described in `strategies/equities/overnight-vs-intraday.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Overnight vs intraday returns" strategy (`strategies/equities/overnight-vs-intraday.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Simple vs log returns](https://hft.md/formulas/time-series/simple-vs-log-returns/)
- [Lesson 07 · Confidence intervals](https://hft.md/learn/confidence-intervals/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Lou, D., Polk, C. & Skouras, S. (2019). *A Tug of War: Overnight Versus Intraday Expected Returns.* Journal of Financial Economics, 134(1).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Cross-sectional momentum](cross-sectional-momentum.md) · [Short-term reversal](short-term-reversal.md) · [Value (book-to-market)](value-book-to-market.md) · [Size (small-cap premium)](size-small-caps.md) · [Low-volatility anomaly](low-volatility.md) · [Betting against beta](betting-against-beta.md) · [Quality / gross profitability](quality-profitability.md) · [Piotroski F-score](piotroski-f-score.md) · [Accrual anomaly](accrual-anomaly.md) · [Asset-growth effect](asset-growth.md) · [52-week-high momentum](52-week-high.md) · [Post-earnings announcement drift (PEAD)](post-earnings-drift.md) · [Earnings-announcement premium](earnings-announcement-premium.md) · [Residual momentum](residual-momentum.md) · [Industry / sector momentum](industry-momentum.md) · [Turn-of-the-month effect](turn-of-the-month.md) · [Pairs trading](pairs-trading.md) · [Statistical arbitrage with PCA](pca-statistical-arbitrage.md) · [Short-interest signal](short-interest.md)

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
