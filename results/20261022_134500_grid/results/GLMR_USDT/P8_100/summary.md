# EMA Hourly Continuation — GLMR/USDT P8_100

**Symbol:** GLMR/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 435 |
| net_profit_factor | 0.4627 |
| net_win_rate | 0.3954 |
| gross_profit_factor | 0.6765 |
| gross_win_rate | 0.4000 |
| sharpe_ratio | -6.8063 |
| sortino_ratio | -2.6926 |
| max_drawdown | 0.8361 |
| cagr | -0.7291 |
| net_avg_win | 41.7036 |
| net_avg_loss | -58.9428 |
| avg_hold_time_bars | 18.3425 |
| exposure | 0.6649 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
