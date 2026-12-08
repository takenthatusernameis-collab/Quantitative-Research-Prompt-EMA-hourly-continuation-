# EMA Hourly Continuation — MBL/USDT P34_55

**Symbol:** MBL/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 504 |
| net_profit_factor | 0.1340 |
| net_win_rate | 0.2956 |
| gross_profit_factor | 0.4360 |
| gross_win_rate | 0.3393 |
| sharpe_ratio | -13.7232 |
| sortino_ratio | -6.0926 |
| max_drawdown | 0.9870 |
| cagr | -0.9563 |
| net_avg_win | 10.2507 |
| net_avg_loss | -32.0981 |
| avg_hold_time_bars | 6.4028 |
| exposure | 0.2667 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
