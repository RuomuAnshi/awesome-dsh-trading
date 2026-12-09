# 📈 Strategy library

**44 strategies** from published research, each rewritten in plain English with rules, data needs, failure modes, the original paper, the maths on [hft.md](https://hft.md), DSH skills in [`.dsh/skills/`](../.dsh/skills/) and copy-paste **Ask DSH** prompts. **13** come with runnable Python in [`code/`](../code/README.md).

> [!IMPORTANT]
> A strategy that worked in a paper is a **hypothesis**, not a money printer. Read [backtesting pitfalls](../backtesting/pitfalls.md) before you trust any number.

## How to read a strategy page

1. **The idea**: what it does, in one paragraph.
2. **Why it might work**: the economic story. No story = probably data-mined.
3. **Rules**: precise enough to code.
4. **How it fails**: the part most people skip.
5. **Ask DSH**: one click to get it explained, coded or attacked.

## Families at a glance

| Family | What you're paid for | Examples |
|---|---|---|
| Momentum / trend | Others under-react, then herd | [XS momentum](equities/cross-sectional-momentum.md), [TS momentum](multi-asset/time-series-momentum.md), [crypto trend](crypto/crypto-trend-following.md) |
| Value / reversal | Others over-react | [Value](equities/value-book-to-market.md), [reversal](equities/short-term-reversal.md), [currency value](currencies/currency-value.md) |
| Carry | Bearing crash risk | [FX carry](currencies/fx-carry.md), [commodity carry](commodities/commodity-term-structure.md), [funding basis](crypto/funding-rate-basis.md) |
| Defensive / low risk | Others' leverage constraints | [Low vol](equities/low-volatility.md), [BAB](equities/betting-against-beta.md), [quality](equities/quality-profitability.md) |
| Risk premia via options | Selling insurance | [Vol risk premium](options-volatility/volatility-risk-premium.md), [dispersion](options-volatility/dispersion-trading.md) |
| Relative value / arbitrage | Providing liquidity | [Pairs](equities/pairs-trading.md), [PCA stat-arb](equities/pca-statistical-arbitrage.md), [market making](market-microstructure/market-making.md) |
| Calendar / seasonal | (Contested) flows & behaviour | [Turn of month](equities/turn-of-the-month.md), [Halloween](multi-asset/halloween-sell-in-may.md) |

## [📊 Equities](equities/README.md)

| Strategy | In one line | Level | Code |
|---|---|---|---|
| [Cross-sectional momentum](equities/cross-sectional-momentum.md) | Buy the recent winners, sell the recent losers. | 🟢 Beginner | ✅ |
| [Short-term reversal](equities/short-term-reversal.md) | Last week's losers bounce, last week's winners give back. | 🟡 Intermediate | ✅ |
| [Value (book-to-market)](equities/value-book-to-market.md) | Cheap stocks have historically beaten expensive ones over long periods. | 🟢 Beginner | — |
| [Size (small-cap premium)](equities/size-small-caps.md) | Smaller companies have historically earned more, with conditions. | 🟢 Beginner | — |
| [Low-volatility anomaly](equities/low-volatility.md) | Boring, calm stocks have delivered about the same return as wild ones, with less risk. | 🟢 Beginner | ✅ |
| [Betting against beta](equities/betting-against-beta.md) | Lever up the low-beta stocks, short the high-beta ones. | 🔴 Advanced | ✅ |
| [Quality / gross profitability](equities/quality-profitability.md) | Profitable, stable, conservatively-financed companies outperform. | 🟡 Intermediate | — |
| [Piotroski F-score](equities/piotroski-f-score.md) | A 9-point accounting checklist to separate good cheap stocks from value traps. | 🟢 Beginner | — |
| [Accrual anomaly](equities/accrual-anomaly.md) | Earnings backed by cash beat earnings made of accounting accruals. | 🟡 Intermediate | — |
| [Asset-growth effect](equities/asset-growth.md) | Companies that bulk up their balance sheet fast tend to disappoint. | 🟡 Intermediate | — |
| [52-week-high momentum](equities/52-week-high.md) | Stocks near their 52-week high keep drifting up. | 🟢 Beginner | — |
| [Post-earnings announcement drift (PEAD)](equities/post-earnings-drift.md) | After a big earnings surprise, the price keeps moving in the same direction for weeks. | 🟡 Intermediate | — |
| [Earnings-announcement premium](equities/earnings-announcement-premium.md) | Stocks earn unusually high returns in the weeks they report earnings. | 🟡 Intermediate | — |
| [Residual momentum](equities/residual-momentum.md) | Momentum with the market and factor noise stripped out; fewer crashes. | 🔴 Advanced | — |
| [Industry / sector momentum](equities/industry-momentum.md) | Rotate into the sectors that have been leading. | 🟢 Beginner | ✅ |
| [Turn-of-the-month effect](equities/turn-of-the-month.md) | Most of the stock market's gains have clustered around month-end. | 🟢 Beginner | ✅ |
| [Overnight vs intraday returns](equities/overnight-vs-intraday.md) | Where in the day do stock returns actually come from? | 🟡 Intermediate | ✅ |
| [Pairs trading](equities/pairs-trading.md) | When two twins drift apart, bet on them coming back together. | 🟢 Beginner | ✅ |
| [Statistical arbitrage with PCA](equities/pca-statistical-arbitrage.md) | Hedge out the market's hidden factors and trade what's left. | 🔴 Advanced | — |
| [Short-interest signal](equities/short-interest.md) | Heavily shorted stocks tend to underperform; lightly shorted ones do fine. | 🟡 Intermediate | — |

## [🌍 Multi-asset](multi-asset/README.md)

| Strategy | In one line | Level | Code |
|---|---|---|---|
| [Time-series momentum (trend following)](multi-asset/time-series-momentum.md) | Each market on its own: long if it's been going up, short if down. | 🟢 Beginner | ✅ |
| [Trend-filter asset allocation (10-month SMA)](multi-asset/trend-filter-asset-allocation.md) | Own each asset class only while it's above its 10-month average. | 🟢 Beginner | ✅ |
| [Dual momentum](multi-asset/dual-momentum.md) | Pick the stronger of US vs world stocks, and only if it beats cash. | 🟢 Beginner | ✅ |
| [Value + momentum everywhere](multi-asset/value-and-momentum-everywhere.md) | Combine cheapness and trend in every asset class; they hedge each other. | 🟡 Intermediate | — |
| [Risk parity](multi-asset/risk-parity.md) | Balance risk, not dollars, across asset classes. | 🟢 Beginner | ✅ |
| [Volatility-managed portfolios](multi-asset/volatility-targeting.md) | Take less risk when markets are wild, more when they're calm. | 🟢 Beginner | ✅ |
| [Halloween effect (“Sell in May”)](multi-asset/halloween-sell-in-may.md) | Stocks have earned most of their returns from November to April. | 🟢 Beginner | — |

## [🛢️ Commodities](commodities/README.md)

| Strategy | In one line | Level | Code |
|---|---|---|---|
| [Commodity carry (term structure)](commodities/commodity-term-structure.md) | Buy commodities in backwardation, short those in contango. | 🟡 Intermediate | — |
| [Commodity momentum](commodities/commodity-momentum.md) | Commodities that have been rising tend to keep rising for a while. | 🟢 Beginner | — |
| [Commodity skewness](commodities/commodity-skewness.md) | Short the lottery-ticket commodities, buy the ones with negative skew. | 🔴 Advanced | — |

## [💱 Currencies](currencies/README.md)

| Strategy | In one line | Level | Code |
|---|---|---|---|
| [FX carry trade](currencies/fx-carry.md) | Borrow in low-interest currencies, invest in high-interest ones. | 🟢 Beginner | — |
| [Dollar carry](currencies/dollar-carry.md) | Go long or short the dollar depending on the US rate gap. | 🟡 Intermediate | — |
| [Currency momentum](currencies/currency-momentum.md) | Currencies that have been appreciating tend to continue. | 🟢 Beginner | — |
| [Currency value (PPP)](currencies/currency-value.md) | Buy currencies that are cheap versus their fair value, sell the expensive ones. | 🟡 Intermediate | — |

## [🎢 Options & volatility](options-volatility/README.md)

| Strategy | In one line | Level | Code |
|---|---|---|---|
| [Volatility risk premium (put writing)](options-volatility/volatility-risk-premium.md) | Options are usually priced for more movement than actually happens; sellers collect the gap. | 🟡 Intermediate | — |
| [VIX futures basis](options-volatility/vix-futures-basis.md) | Trade the gap between VIX futures and the spot VIX. | 🔴 Advanced | — |
| [Dispersion trading](options-volatility/dispersion-trading.md) | Sell index volatility, buy single-stock volatility: a bet on correlation. | 🔴 Advanced | — |

## [🪙 Crypto](crypto/README.md)

| Strategy | In one line | Level | Code |
|---|---|---|---|
| [Crypto trend following](crypto/crypto-trend-following.md) | Ride Bitcoin and Ethereum when they trend, step aside when they don't. | 🟢 Beginner | ✅ |
| [Crypto factors (size, momentum)](crypto/crypto-cross-sectional-factors.md) | Small coins and recent winners have earned premia in the cross-section of crypto. | 🟡 Intermediate | — |
| [Funding-rate carry / cash-and-carry basis](crypto/funding-rate-basis.md) | Hold spot, short the perpetual, collect funding. | 🟡 Intermediate | — |

## [⚡ Market microstructure & HFT](market-microstructure/README.md)

| Strategy | In one line | Level | Code |
|---|---|---|---|
| [Market making (Avellaneda–Stoikov)](market-microstructure/market-making.md) | Quote both sides, earn the spread, manage your inventory. | 🔴 Advanced | — |
| [Order-flow / order-book imbalance](market-microstructure/order-book-imbalance.md) | More buy pressure at the top of the book tends to precede upticks. | 🔴 Advanced | — |
| [Optimal execution (VWAP / implementation shortfall)](market-microstructure/optimal-execution.md) | How to buy a big position without moving the price against yourself. | 🟡 Intermediate | — |
| [Prediction-market mispricing](market-microstructure/prediction-market-mispricing.md) | Prices are probabilities: trade when your probability is better. | 🟡 Intermediate | — |

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
