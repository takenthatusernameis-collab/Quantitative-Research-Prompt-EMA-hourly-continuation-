# EMA Hourly Continuation — POND/USDT P34_89

**Symbol:** POND/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 449 |
| net_profit_factor | 0.4318 |
| net_win_rate | 0.3630 |
| gross_profit_factor | 0.7436 |
| gross_win_rate | 0.3786 |
| sharpe_ratio | -8.2935 |
| sortino_ratio | -3.3434 |
| max_drawdown | 0.8954 |
| cagr | -0.8026 |
| net_avg_win | 41.5676 |
| net_avg_loss | -54.8676 |
| avg_hold_time_bars | 7.1314 |
| exposure | 0.2668 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
