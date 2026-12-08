# EMA Hourly Continuation — LYX/USDT P8_200

**Symbol:** LYX/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 301 |
| net_profit_factor | 0.7553 |
| net_win_rate | 0.4850 |
| gross_profit_factor | 0.9510 |
| gross_win_rate | 0.4884 |
| sharpe_ratio | -2.0675 |
| sortino_ratio | -0.6913 |
| max_drawdown | 0.4296 |
| cagr | -0.2757 |
| net_avg_win | 75.5005 |
| net_avg_loss | -94.1542 |
| avg_hold_time_bars | 30.3056 |
| exposure | 0.7602 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
