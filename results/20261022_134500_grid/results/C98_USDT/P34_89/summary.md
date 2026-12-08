# EMA Hourly Continuation — C98/USDT P34_89

**Symbol:** C98/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 363 |
| net_profit_factor | 0.5240 |
| net_win_rate | 0.4463 |
| gross_profit_factor | 0.8624 |
| gross_win_rate | 0.4656 |
| sharpe_ratio | -5.0403 |
| sortino_ratio | -1.8309 |
| max_drawdown | 0.7070 |
| cagr | -0.5840 |
| net_avg_win | 47.5104 |
| net_avg_loss | -73.0787 |
| avg_hold_time_bars | 9.3085 |
| exposure | 0.2816 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
