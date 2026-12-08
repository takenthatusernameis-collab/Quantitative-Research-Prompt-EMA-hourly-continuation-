# EMA Hourly Continuation — POND/USDT P34_50

**Symbol:** POND/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 580 |
| net_profit_factor | 0.2675 |
| net_win_rate | 0.3207 |
| gross_profit_factor | 0.6638 |
| gross_win_rate | 0.3500 |
| sharpe_ratio | -12.8067 |
| sortino_ratio | -5.9864 |
| max_drawdown | 0.9831 |
| cagr | -0.9489 |
| net_avg_win | 19.2995 |
| net_avg_loss | -34.0602 |
| avg_hold_time_bars | 3.2379 |
| exposure | 0.1565 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
