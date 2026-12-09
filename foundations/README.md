# 🧮 Foundations

The maths behind every strategy in this repo, explained for traders, not mathematicians. Each page gives you the **intuition**, the **one formula that matters**, **why a trader cares**, a link to the **interactive 3D version on [hft.md](https://hft.md)**, and an **Ask DSH** button to drill it.

| Page | Covers | Interactive |
|---|---|---|
| [🎲 Probability](probability.md) | Bayes, expected value, variance, fat tails, correlation | [hft.md lessons 1–5](https://hft.md/learn/) |
| [📊 Statistics](statistics.md) | LLN & CLT, confidence intervals, t-stats, regression, multiple testing | [Lessons 6–7, 10](https://hft.md/learn/) |
| [⏱️ Time series](time-series.md) | Returns, autocorrelation, mean reversion, volatility clustering, GARCH | [Time-series formulas](https://hft.md/formulas/time-series/) |
| [🤖 Machine learning](machine-learning.md) | Overfitting, bias–variance, regularisation, PCA, proper validation | [Lessons 8–12](https://hft.md/learn/) |
| [🎢 Options maths](options-math.md) | Payoffs, Black–Scholes, Greeks, implied volatility | [Options formulas](https://hft.md/formulas/options/) |

> [!TIP]
> Prefer reading books? hft.md's **[Quant shelf](https://hft.md/quant-books/)** has 216 maths and quant books arranged as a reading map. You can even give the whole shelf to DSH in one link: **[hft.md/books/llms](https://hft.md/books/llms/)**.

> 💬 **Paste into DSH:** I want to learn the maths for quantitative trading. Ask me 5 diagnostic questions (one at a time) covering algebra, probability, statistics, linear algebra and calculus. Based on my answers tell me exactly which topics I can skip and which I must study first, with a 3-week plan.

## The cheat sheet

| Idea | Formula | One-line meaning |
|---|---|---|
| Expected value | E[X] = Σ pᵢ·xᵢ | Average outcome if you repeat the bet forever |
| Variance | Var(X) = E[(X − μ)²] | How spread out outcomes are |
| Volatility scaling | σ_T = σ_daily · √T | Risk grows with the square root of time |
| Sharpe ratio | (mean return − risk-free) / volatility | Return per unit of risk |
| t-stat of a strategy | ≈ Sharpe × √years | How sure you can be the edge isn't luck |
| Correlation | ρ = Cov(X,Y) / (σₓσᵧ) | Do two things move together? (−1 to +1) |
| Portfolio variance (2 assets) | w₁²σ₁² + w₂²σ₂² + 2w₁w₂ρσ₁σ₂ | Why diversification works |
| Beta | Cov(stock, market) / Var(market) | Sensitivity to the market |
| Kelly fraction | f* = edge / odds = p − q/b | Growth-optimal bet size (use half) |
| Loss recovery | gain needed = 1/(1 − loss) − 1 | −50% needs +100% to recover |

All with live 3D models: **[hft.md/formulas](https://hft.md/formulas/)**

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
