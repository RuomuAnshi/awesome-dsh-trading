"""
Overnight vs intraday returns (Lou, Polk & Skouras, 2019 study this "tug of war").
Split an index's return into close->open (overnight) and open->close (intraday)
and see where the long-run gains came from. Costs are charged on both legs:
holding overnight and again intraday is two round trips a day.

Guide: strategies/equities/overnight-vs-intraday.md
By @RitOnchain | https://x.com/RitOnchain | maths at https://hft.md
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import pandas as pd
from qtlib import base_args, load_prices, stats

def main():
    p = base_args(__doc__.splitlines()[1], ["SPY"], start="2000-01-01")
    a = p.parse_args()
    close, open_ = load_prices(a.tickers[:1], a.start, a.end, a.synthetic, with_open=True)
    c, o = close.iloc[:, 0], open_.iloc[:, 0]
    overnight = o / c.shift(1) - 1
    intraday = c / o - 1
    cost = 2 * a.cost_bps / 10_000          # in at the close/open and out again, every day
    series = {
        "overnight (close->open)": overnight,
        "intraday (open->close)": intraday,
        "buy & hold": c.pct_change(),
    }
    split = overnight.index[int(len(overnight) * 0.7)]
    rows = {}
    for name, rets in series.items():
        rows[f"{name} (gross, full)"] = stats(rets)
        if name != "buy & hold":                     # the benchmark barely trades
            rows[f"{name} (net, full)"] = stats(rets - cost)
            rows[f"{name} (net, last 30%)"] = stats((rets - cost).loc[split:])
        else:
            rows[f"{name} (gross, last 30%)"] = stats(rets.loc[split:])
    table = pd.DataFrame(rows).T
    pd.set_option("display.width", 160)
    print(f"\n cost: {a.cost_bps:.0f} bps per unit of turnover, 2 units a day  |  hold-out starts {split.date()}")
    print(table.to_string())
    print("\n A leg that only looks good gross is not a strategy: it has to survive those two round trips a day.")
    print(" More free quant tools: https://hft.md  |  follow https://x.com/RitOnchain")

if __name__ == "__main__":
    main()
