# EMA Hourly Continuation — OVR/USDT P21_200

**Symbol:** OVR/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 141 |
| net_profit_factor | 0.5113 |
| net_win_rate | 0.4326 |
| gross_profit_factor | 0.7997 |
| gross_win_rate | 0.4539 |
| sharpe_ratio | -3.1994 |
| sortino_ratio | -0.7126 |
| max_drawdown | 0.4187 |
| cagr | -0.3030 |
| net_avg_win | 66.9123 |
| net_avg_loss | -99.7885 |
| avg_hold_time_bars | 50.4610 |
| exposure | 0.5929 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
