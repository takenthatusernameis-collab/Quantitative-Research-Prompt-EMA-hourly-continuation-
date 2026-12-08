# EMA Hourly Continuation — GLMR/USDT P21_200

**Symbol:** GLMR/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 219 |
| net_profit_factor | 0.6293 |
| net_win_rate | 0.4566 |
| gross_profit_factor | 0.8474 |
| gross_win_rate | 0.4612 |
| sharpe_ratio | -2.8550 |
| sortino_ratio | -0.8055 |
| max_drawdown | 0.4187 |
| cagr | -0.3160 |
| net_avg_win | 68.8569 |
| net_avg_loss | -91.9471 |
| avg_hold_time_bars | 37.2557 |
| exposure | 0.6799 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
