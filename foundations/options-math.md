<sub>[Foundations](README.md)</sub>

# 🎢 Options maths for traders

Options let you trade volatility, not just direction. You need a handful of ideas, not the full stochastic calculus.

---

## Payoffs

- **Call:** right to buy at strike K → payoff max(S − K, 0)
- **Put:** right to sell at K → payoff max(K − S, 0)
- Buyers have limited loss (the premium); sellers have limited gain and potentially large loss.

📘 [Payoff diagrams (3D)](https://hft.md/formulas/options/payoff/)

## Put–call parity

C − P = S − K·e^(−rT) (European options, no dividends). If this breaks, there's an arbitrage. It also means a call is a put plus stock, minus a bond.

📘 [Put–call parity](https://hft.md/formulas/options/put-call-parity/) · [Forward price](https://hft.md/formulas/options/forward-price/)

## Black–Scholes in one paragraph

Assume the stock follows geometric Brownian motion with constant volatility σ. Then an option can be perfectly hedged by continuously trading the stock, so its price doesn't depend on expected return, only on S, K, T, r and σ. The only unobservable input is **σ**.

📘 [Geometric Brownian motion](https://hft.md/formulas/options/geometric-brownian-motion/) · [Black–Scholes call](https://hft.md/formulas/options/black-scholes-call/) · [put](https://hft.md/formulas/options/black-scholes-put/) · [Binomial tree](https://hft.md/formulas/options/binomial-tree/)

## Implied volatility

Plug the market price into Black–Scholes and solve for σ: that's implied volatility (IV), the market's forecast of future volatility plus a risk premium. Comparing IV with realised volatility is the basis of the [volatility risk premium](../strategies/options-volatility/volatility-risk-premium.md).

📘 [Implied volatility](https://hft.md/formulas/options/implied-volatility/)

## The Greeks

| Greek | Sensitivity to | Trader's meaning |
|---|---|---|
| [Delta](https://hft.md/formulas/options/delta/) | Underlying price | Equivalent shares held; hedge ratio |
| [Gamma](https://hft.md/formulas/options/gamma/) | Change in delta | How fast your hedge goes stale; long gamma loves big moves |
| [Vega](https://hft.md/formulas/options/vega/) | Implied volatility | Your volatility bet |
| [Theta](https://hft.md/formulas/options/theta/) | Time passing | Daily rent paid by option buyers to sellers |
| [Rho](https://hft.md/formulas/options/rho/) | Interest rates | Usually minor for short-dated options |

**Gamma vs theta** is the central trade-off: long options = long gamma, pay theta; short options = collect theta, short gamma. [Gamma scalping](https://hft.md/formulas/options/gamma-scalping/) shows how delta-hedging turns realised volatility into P&L.

> 💬 **Paste into DSH:** Explain options Greeks to me using one running example: a 30-day at-the-money call on a $100 stock with 20% implied volatility. Show approximate delta, gamma, vega and theta values, what happens to my P&L if the stock moves 5% tomorrow vs stays flat for a week, and why option sellers are "short gamma". Then quiz me.

## DSH tools for options

- [trading_skills](https://quants.md/skills/trading-skills/) on quants.md: an agent as an options adviser (chains, spreads, Greeks, risk)
- [Alpha Vantage MCP](https://quants.md/mcps/alpha-vantage-mcp/): options with Greeks via a free key

---

Back to [🧮 Foundations](README.md) · On to [📈 Strategies](../strategies/README.md)

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
