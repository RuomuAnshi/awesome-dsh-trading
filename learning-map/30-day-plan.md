# 📅 The 30-Day Plan

One focused hour a day. Each day has **one thing to read or watch**, **one thing to do**, and usually **one DSH prompt** to learn faster. Tick the boxes as you go (fork the repo and edit this file, or copy it into your notes).

> [!NOTE]
> Fell behind? Skip ahead. Momentum beats perfection. The full reference is the [learning map](README.md).

## Week 1 · Probability intuition

- [ ] **Day 1**: Read [Stage 0](README.md#stage-0--orientation-day-1). Write down in one paragraph why you want to learn this.
- [ ] **Day 2**: [Bayes' theorem](https://hft.md/learn/bayes/) on hft.md. Do the “make your guess” puzzle on the [hft.md home page](https://hft.md).
- [ ] **Day 3**: [Expected value](https://hft.md/learn/expectation/).
> 💬 **Paste into DSH:** Give me 5 trading-flavoured expected value problems, one at a time, including costs. Wait for my answer each time.
- [ ] **Day 4**: [Variance](https://hft.md/learn/variance/) and [why volatility scales with √t](https://hft.md/formulas/time-series/volatility-scaling/).
- [ ] **Day 5**: [Distributions](https://hft.md/learn/distributions/). Read [fat tails](../foundations/probability.md#distributions-and-fat-tails).
- [ ] **Day 6**: [Correlation](https://hft.md/learn/correlation/). Read [diversification](https://hft.md/formulas/risk/diversification/).
- [ ] **Day 7**: Review.
> 💬 **Paste into DSH:** Quiz me with 10 mixed questions on Bayes, expected value, variance, distributions and correlation for trading. One at a time; keep score.

## Week 2 · Statistics & Python

- [ ] **Day 8**: Install Python and run your first script: [code/README.md](../code/README.md).
- [ ] **Day 9**: [LLN & CLT](https://hft.md/learn/lln-clt/). Why one lucky year proves nothing.
- [ ] **Day 10**: [Confidence intervals](https://hft.md/learn/confidence-intervals/) + [t-statistic](https://hft.md/formulas/statistics/t-statistic/).
- [ ] **Day 11**: [Regression](https://hft.md/learn/regression/). Compute a stock's beta in Python.
- [ ] **Day 12**: Data day: [data sources](../tools/data-sources.md). Download SPY, TLT, GLD; compute returns, vol, correlation, drawdown.
- [ ] **Day 13**: [Time series basics](../foundations/time-series.md): autocorrelation, mean reversion, volatility clustering.
- [ ] **Day 14**: Review and rest. Skim the [glossary](../glossary.md).

## Week 3 · Strategies

- [ ] **Day 15**: [Strategy families](../strategies/README.md#families-at-a-glance). Who is on the other side of each trade?
- [ ] **Day 16**: [Time-series momentum](../strategies/multi-asset/time-series-momentum.md). Run `python code/strategies/time_series_momentum.py`.
- [ ] **Day 17**: [Cross-sectional momentum](../strategies/equities/cross-sectional-momentum.md). Run its script.
- [ ] **Day 18**: [Value](../strategies/equities/value-book-to-market.md) + [quality](../strategies/equities/quality-profitability.md).
- [ ] **Day 19**: [Low volatility](../strategies/equities/low-volatility.md). Run its script; compare Sharpe, not CAGR.
- [ ] **Day 20**: [FX carry](../strategies/currencies/fx-carry.md) + [vol risk premium](../strategies/options-volatility/volatility-risk-premium.md): “selling insurance”.
- [ ] **Day 21**: [Pairs trading](../strategies/equities/pairs-trading.md). Run it on two tickers you choose.

## Week 4 · Backtesting, risk, DSH

- [ ] **Day 22**: [The 12 backtesting pitfalls](../backtesting/pitfalls.md).
- [ ] **Day 23**: [Metrics that matter](../backtesting/metrics.md). Run any strategy with `--synthetic`. Does it “work” on noise?
- [ ] **Day 24**: [Pre-flight checklist](../backtesting/checklist.md). Apply it to one script.
- [ ] **Day 25**: [Position sizing](../risk/position-sizing.md) + [Kelly](../risk/kelly.md) + [hft.md Kelly lesson](https://hft.md/learn/kelly/).
- [ ] **Day 26**: [Drawdowns & crashes](../risk/drawdowns-and-crashes.md) + [hft.md crash guide](https://hft.md/crash/).
- [ ] **Day 27**: [DSH setup](../dsh/getting-started.md). Open this repo in DSH and try the `learn` skill.
- [ ] **Day 28**: [Workflow: idea → spec → backtest](../dsh/workflows.md). Write the spec for your own idea.
- [ ] **Day 29**: Backtest your idea with a hold-out, then let the `critique` skill tear it apart.
> 💬 **Paste into DSH:** Act as a hostile quant reviewer. I'll paste my backtest code and results; give pass/fix/reject with reasons and the next 3 tests to run.
- [ ] **Day 30**: Write your rules for paper trading: max loss per day, exit criteria, what would prove you wrong. 🎉

**Finished?** Post your Day-30 backtest chart on 𝕏 and tag **[@RitOnchain](https://x.com/RitOnchain)**. I share the good ones.

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
