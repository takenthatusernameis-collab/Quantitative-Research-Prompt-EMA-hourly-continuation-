# EMA Hourly Continuation — PEAQ/USDT P21_200

**Symbol:** PEAQ/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 212 |
| net_profit_factor | 0.6947 |
| net_win_rate | 0.4811 |
| gross_profit_factor | 0.9258 |
| gross_win_rate | 0.4858 |
| sharpe_ratio | -2.1080 |
| sortino_ratio | -0.5856 |
| max_drawdown | 0.3561 |
| cagr | -0.2428 |
| net_avg_win | 70.6642 |
| net_avg_loss | -94.3234 |
| avg_hold_time_bars | 35.8208 |
| exposure | 0.6328 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
