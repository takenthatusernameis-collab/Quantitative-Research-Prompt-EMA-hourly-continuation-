# EMA Hourly Continuation — ELA/USDT P12_55

**Symbol:** ELA/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 621 |
| net_profit_factor | 0.3714 |
| net_win_rate | 0.3881 |
| gross_profit_factor | 0.6381 |
| gross_win_rate | 0.3977 |
| sharpe_ratio | -9.3973 |
| sortino_ratio | -4.4346 |
| max_drawdown | 0.9533 |
| cagr | -0.8887 |
| net_avg_win | 23.3064 |
| net_avg_loss | -39.7964 |
| avg_hold_time_bars | 7.7021 |
| exposure | 0.3986 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
