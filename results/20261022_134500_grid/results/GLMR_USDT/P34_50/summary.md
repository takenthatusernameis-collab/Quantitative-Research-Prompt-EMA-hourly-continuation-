# EMA Hourly Continuation — GLMR/USDT P34_50

**Symbol:** GLMR/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 579 |
| net_profit_factor | 0.3511 |
| net_win_rate | 0.3921 |
| gross_profit_factor | 0.8334 |
| gross_win_rate | 0.4180 |
| sharpe_ratio | -10.6999 |
| sortino_ratio | -4.9663 |
| max_drawdown | 0.9675 |
| cagr | -0.9161 |
| net_avg_win | 23.0362 |
| net_avg_loss | -42.3117 |
| avg_hold_time_bars | 2.8152 |
| exposure | 0.1358 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
