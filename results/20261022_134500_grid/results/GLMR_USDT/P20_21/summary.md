# EMA Hourly Continuation — GLMR/USDT P20_21

**Symbol:** GLMR/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 737 |
| net_profit_factor | 0.1504 |
| net_win_rate | 0.2754 |
| gross_profit_factor | 0.7586 |
| gross_win_rate | 0.3446 |
| sharpe_ratio | -18.9291 |
| sortino_ratio | -10.4057 |
| max_drawdown | 0.9996 |
| cagr | -0.9968 |
| net_avg_win | 8.7176 |
| net_avg_loss | -22.0333 |
| avg_hold_time_bars | 2.0882 |
| exposure | 0.1283 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
