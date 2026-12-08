# EMA Hourly Continuation — GLMR/USDT P34_55

**Symbol:** GLMR/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 567 |
| net_profit_factor | 0.3345 |
| net_win_rate | 0.3951 |
| gross_profit_factor | 0.7435 |
| gross_win_rate | 0.4109 |
| sharpe_ratio | -10.2389 |
| sortino_ratio | -4.6814 |
| max_drawdown | 0.9611 |
| cagr | -0.9043 |
| net_avg_win | 21.5393 |
| net_avg_loss | -42.0486 |
| avg_hold_time_bars | 3.1252 |
| exposure | 0.1477 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
