# EMA Hourly Continuation — ORAI/USDT P100_144

**Symbol:** ORAI/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 294 |
| net_profit_factor | 0.4793 |
| net_win_rate | 0.4048 |
| gross_profit_factor | 0.7309 |
| gross_win_rate | 0.4082 |
| sharpe_ratio | -5.5645 |
| sortino_ratio | -1.8248 |
| max_drawdown | 0.7168 |
| cagr | -0.5801 |
| net_avg_win | 53.7798 |
| net_avg_loss | -76.3064 |
| avg_hold_time_bars | 4.6735 |
| exposure | 0.1145 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
