# EMA Hourly Continuation — OVR/USDT P50_55

**Symbol:** OVR/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 270 |
| net_profit_factor | 0.1131 |
| net_win_rate | 0.2815 |
| gross_profit_factor | 0.4995 |
| gross_win_rate | 0.3852 |
| sharpe_ratio | -11.3112 |
| sortino_ratio | -3.8731 |
| max_drawdown | 0.9445 |
| cagr | -0.8789 |
| net_avg_win | 15.8519 |
| net_avg_loss | -54.8963 |
| avg_hold_time_bars | 2.6778 |
| exposure | 0.0602 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
