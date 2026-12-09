<sub>[Strategies](../README.md) › [📊 Equities](README.md)</sub>

# Short-term reversal

> **Last week's losers bounce, last week's winners give back.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟡 Intermediate | Weekly | Large liquid stocks | [`code/strategies/short_term_reversal.py`](../../code/strategies/short_term_reversal.py) |

## 💡 The idea in plain English

Over very short horizons (a week to a month) the effect flips: stocks that fell the most tend to recover a little and those that jumped tend to slip. The strategy buys the losers and shorts the winners, betting on that snap-back.

## 🤔 Why might it work?

- Part of a big move is often temporary price pressure from a large buyer or seller, not new information.
- Market makers who absorb that flow demand a reward for providing liquidity, and this is that reward.

## 📐 The rules

1. Each week, rank stocks by their past 5-day return.
2. Long the bottom 20%, short the top 20%, equal weight.
3. Hold one week; skip names with earnings or big news if you can (news-driven moves reverse less).

## 🗂️ Data you need

- Daily prices
- Ideally bid–ask spreads, because costs decide whether this works

## ⚠️ How it fails (read this twice)

- The gross edge is small and turnover is huge, so at realistic costs it can disappear completely. The script lets you try `--cost-bps 0` vs `30`.
- It suffers in high-volatility selloffs when losers keep falling.

## 🧪 Run it yourself

```bash
# from the repo root
pip install -r code/requirements.txt
python code/strategies/short_term_reversal.py            # real data from Yahoo Finance
python code/strategies/short_term_reversal.py --synthetic # offline, random data (a good strategy should NOT shine here)
python code/strategies/short_term_reversal.py --plot      # save an equity curve PNG
```

> 💬 **Paste into DSH:** Run `python code/strategies/short_term_reversal.py --synthetic`, then read strategies/equities/short-term-reversal.md and explain the output table to me. Then suggest one honest robustness test, implement it, and run it.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/equities/short-term-reversal.md` and teach me the "Short-term reversal" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/equities/short-term-reversal.md` as the spec, write a complete, runnable Python backtest of "Short-term reversal" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Short-term reversal" strategy described in `strategies/equities/short-term-reversal.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Short-term reversal" strategy (`strategies/equities/short-term-reversal.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Mean-reversion half-life](https://hft.md/formulas/time-series/mean-reversion-half-life/)
- [AR(1) model](https://hft.md/formulas/time-series/ar1/)
- [Square-root impact](https://hft.md/formulas/market-making/square-root-impact/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Jegadeesh, N. (1990). *Evidence of Predictable Behavior of Security Returns.* Journal of Finance, 45(3). Also Lehmann, B. (1990), Quarterly Journal of Economics.

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Cross-sectional momentum](cross-sectional-momentum.md) · [Value (book-to-market)](value-book-to-market.md) · [Size (small-cap premium)](size-small-caps.md) · [Low-volatility anomaly](low-volatility.md) · [Betting against beta](betting-against-beta.md) · [Quality / gross profitability](quality-profitability.md) · [Piotroski F-score](piotroski-f-score.md) · [Accrual anomaly](accrual-anomaly.md) · [Asset-growth effect](asset-growth.md) · [52-week-high momentum](52-week-high.md) · [Post-earnings announcement drift (PEAD)](post-earnings-drift.md) · [Earnings-announcement premium](earnings-announcement-premium.md) · [Residual momentum](residual-momentum.md) · [Industry / sector momentum](industry-momentum.md) · [Turn-of-the-month effect](turn-of-the-month.md) · [Overnight vs intraday returns](overnight-vs-intraday.md) · [Pairs trading](pairs-trading.md) · [Statistical arbitrage with PCA](pca-statistical-arbitrage.md) · [Short-interest signal](short-interest.md)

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
