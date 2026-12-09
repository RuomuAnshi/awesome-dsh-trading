<sub>[Strategies](../README.md) › [🪙 Crypto](README.md)</sub>

# Crypto trend following

> **Ride Bitcoin and Ethereum when they trend, step aside when they don't.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟢 Beginner | Daily to weekly | BTC, ETH, majors | [`code/strategies/crypto_trend.py`](../../code/strategies/crypto_trend.py) |

## 💡 The idea in plain English

Crypto has shown strong time-series momentum: past returns predict near-future returns. A simple moving-average filter, sized by volatility, captures much of the upside while sidestepping part of the brutal drawdowns.

## 🤔 Why might it work?

- Attention and investor-flow effects are strong in crypto; news spreads through social media in waves.

## 📐 The rules

1. Hold an asset only if its price is above its 50-day moving average.
2. Size each position to ~40% annual volatility (crypto vol is 3–4× stocks).
3. Crypto trades 365 days a year, so annualise with 365, not 252.

## 🗂️ Data you need

- Daily crypto prices (Yahoo, exchange APIs via CCXT)

## ⚠️ How it fails (read this twice)

- Short history and huge regime changes; out-of-sample results vary a lot.
- Exchange risk: keep exposure on venues you trust.

## 🧪 Run it yourself

```bash
# from the repo root
pip install -r code/requirements.txt
python code/strategies/crypto_trend.py            # real data from Yahoo Finance
python code/strategies/crypto_trend.py --synthetic # offline, random data (a good strategy should NOT shine here)
python code/strategies/crypto_trend.py --plot      # save an equity curve PNG
```

> 💬 **Paste into DSH:** Run `python code/strategies/crypto_trend.py --synthetic`, then read strategies/crypto/crypto-trend-following.md and explain the output table to me. Then suggest one honest robustness test, implement it, and run it.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/crypto/crypto-trend-following.md` and teach me the "Crypto trend following" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/crypto/crypto-trend-following.md` as the spec, write a complete, runnable Python backtest of "Crypto trend following" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Crypto trend following" strategy described in `strategies/crypto/crypto-trend-following.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Crypto trend following" strategy (`strategies/crypto/crypto-trend-following.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [EWMA volatility](https://hft.md/formulas/time-series/ewma-volatility/)
- [Volatility scaling](https://hft.md/formulas/time-series/volatility-scaling/)
- [Autocorrelation](https://hft.md/formulas/time-series/autocorrelation/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Liu, Y. & Tsyvinski, A. (2021). *Risks and Returns of Cryptocurrency.* Review of Financial Studies, 34(6).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Crypto factors (size, momentum)](crypto-cross-sectional-factors.md) · [Funding-rate carry / cash-and-carry basis](funding-rate-basis.md)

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
