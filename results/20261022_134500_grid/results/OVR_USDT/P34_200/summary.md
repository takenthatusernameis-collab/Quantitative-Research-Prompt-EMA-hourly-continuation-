# EMA Hourly Continuation — OVR/USDT P34_200

**Symbol:** OVR/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 152 |
| net_profit_factor | 0.5159 |
| net_win_rate | 0.4474 |
| gross_profit_factor | 0.8090 |
| gross_win_rate | 0.4539 |
| sharpe_ratio | -3.2690 |
| sortino_ratio | -0.7548 |
| max_drawdown | 0.4106 |
| cagr | -0.3152 |
| net_avg_win | 63.4134 |
| net_avg_loss | -99.5034 |
| avg_hold_time_bars | 35.6645 |
| exposure | 0.4517 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
