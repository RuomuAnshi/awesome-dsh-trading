<sub>[Foundations](README.md)</sub>

# ⏱️ Time series for traders

Prices are a sequence in time, and almost every quant concept is about how today relates to yesterday.

---

## Returns: simple vs log

- Simple return: rₜ = Pₜ / Pₜ₋₁ − 1 (adds across **assets** in a portfolio)
- Log return: ln(Pₜ / Pₜ₋₁) (adds across **time**)

Use simple returns for portfolio maths, log returns for compounding/statistics. Always use **adjusted** prices (splits, dividends).

📘 [Simple vs log returns](https://hft.md/formulas/time-series/simple-vs-log-returns/) · [Log-return approximation](https://hft.md/formulas/mental-math/log-return-approx/)

## Random walks

If prices are a pure random walk, past moves say nothing about future moves, and most trading rules are noise. Every strategy is a claim that prices are **not** a perfect random walk in some specific way.

📘 [Random walk (3D)](https://hft.md/formulas/time-series/random-walk/)

## Autocorrelation: momentum vs mean reversion

Autocorrelation = correlation of a series with its own past.

- **Positive** autocorrelation at some horizon → trends persist → [momentum](../strategies/multi-asset/time-series-momentum.md)
- **Negative** autocorrelation → moves reverse → [reversal](../strategies/equities/short-term-reversal.md), [pairs](../strategies/equities/pairs-trading.md)

📘 [Autocorrelation](https://hft.md/formulas/time-series/autocorrelation/) · [AR(1)](https://hft.md/formulas/time-series/ar1/)

## Mean reversion and half-life

For a spread that follows sₜ = φ·sₜ₋₁ + ε, the **half-life** (time for a gap to close halfway) is ln(0.5) / ln(φ). It tells you how long a pairs trade should take; if the half-life is longer than you can hold, don't trade it.

📘 [Mean-reversion half-life](https://hft.md/formulas/time-series/mean-reversion-half-life/)

> 💬 **Paste into DSH:** Write Python that takes two price series, builds a log-price spread with a rolling hedge ratio, tests it for stationarity with an ADF test, estimates the AR(1) coefficient and half-life, and tells me in plain English whether it's tradeable as a pair.

## Volatility clustering

Calm periods follow calm, wild follow wild. That's why recent volatility predicts near-future volatility, the basis of [volatility targeting](../strategies/multi-asset/volatility-targeting.md) and most position sizing.

- **EWMA volatility:** σ²ₜ = λ·σ²ₜ₋₁ + (1 − λ)·r²ₜ₋₁ (RiskMetrics used λ = 0.94)
- **GARCH(1,1):** adds a long-run average volatility the estimate reverts toward

📘 [EWMA volatility](https://hft.md/formulas/time-series/ewma-volatility/) · [GARCH](https://hft.md/formulas/time-series/garch/) · [Volatility scaling](https://hft.md/formulas/time-series/volatility-scaling/)

## Stationarity

Most statistics assume the process doesn't change over time. Prices aren't stationary; returns roughly are; spreads may or may not be. Markets also change **regimes** (low-rate vs high-rate eras, pre/post decimalisation). Results from one regime may not carry over.

> 💬 **Paste into DSH:** Explain stationarity, regimes and structural breaks to me as a trader, with 3 historical examples where a strategy stopped working because the regime changed. Then show me Python to detect a structural break in a strategy's returns.

---

**Next:** [🤖 Machine learning →](machine-learning.md)

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
