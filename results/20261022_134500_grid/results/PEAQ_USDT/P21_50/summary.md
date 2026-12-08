# EMA Hourly Continuation — PEAQ/USDT P21_50

**Symbol:** PEAQ/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 512 |
| net_profit_factor | 0.4926 |
| net_win_rate | 0.4473 |
| gross_profit_factor | 0.8026 |
| gross_win_rate | 0.4590 |
| sharpe_ratio | -6.2084 |
| sortino_ratio | -2.6736 |
| max_drawdown | 0.8467 |
| cagr | -0.7249 |
| net_avg_win | 35.1586 |
| net_avg_loss | -57.7548 |
| avg_hold_time_bars | 5.0098 |
| exposure | 0.2137 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
