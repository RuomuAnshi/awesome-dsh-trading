<sub>[Strategies](../README.md) › [🌍 Multi-asset](README.md)</sub>

# Risk parity

> **Balance risk, not dollars, across asset classes.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟢 Beginner | Monthly | Stocks, bonds, gold, commodities | [`code/strategies/risk_parity.py`](../../code/strategies/risk_parity.py) |

## 💡 The idea in plain English

A 60/40 portfolio gets about 90% of its risk from stocks. Risk parity weights each asset so it contributes the same risk: lots of low-volatility bonds, less of volatile stocks. Institutional versions then lever the whole portfolio up to a target volatility.

## 🤔 Why might it work?

- Diversification is the only free lunch; spreading risk evenly makes better use of it.
- Leverage-averse investors overpay for risky assets, so safer assets offer more return per unit of risk.

## 📐 The rules

1. Simple version: weight ∝ 1 / volatility (6-month window), rebalance monthly.
2. Full version: equalise each asset's contribution to portfolio variance using the covariance matrix.
3. Optional: scale the whole portfolio to ~10% volatility.

## 🗂️ Data you need

- Daily prices of asset-class ETFs

## ⚠️ How it fails (read this twice)

- When stocks and bonds fall together (2022), risk parity suffers.
- Leverage adds funding cost and margin risk.

## 🧪 Run it yourself

```bash
# from the repo root
pip install -r code/requirements.txt
python code/strategies/risk_parity.py            # real data from Yahoo Finance
python code/strategies/risk_parity.py --synthetic # offline, random data (a good strategy should NOT shine here)
python code/strategies/risk_parity.py --plot      # save an equity curve PNG
```

> 💬 **Paste into DSH:** Run `python code/strategies/risk_parity.py --synthetic`, then read strategies/multi-asset/risk-parity.md and explain the output table to me. Then suggest one honest robustness test, implement it, and run it.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/multi-asset/risk-parity.md` and teach me the "Risk parity" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/multi-asset/risk-parity.md` as the spec, write a complete, runnable Python backtest of "Risk parity" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Risk parity" strategy described in `strategies/multi-asset/risk-parity.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Risk parity" strategy (`strategies/multi-asset/risk-parity.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Portfolio variance](https://hft.md/formulas/risk/portfolio-variance/)
- [Minimum variance](https://hft.md/formulas/risk/minimum-variance/)
- [Diversification](https://hft.md/formulas/risk/diversification/)
- [How elite funds survive a crash](https://hft.md/crash/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Asness, C. S., Frazzini, A. & Pedersen, L. H. (2012). *Leverage Aversion and Risk Parity.* Financial Analysts Journal, 68(1).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Time-series momentum (trend following)](time-series-momentum.md) · [Trend-filter asset allocation (10-month SMA)](trend-filter-asset-allocation.md) · [Dual momentum](dual-momentum.md) · [Value + momentum everywhere](value-and-momentum-everywhere.md) · [Volatility-managed portfolios](volatility-targeting.md) · [Halloween effect (“Sell in May”)](halloween-sell-in-may.md)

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
