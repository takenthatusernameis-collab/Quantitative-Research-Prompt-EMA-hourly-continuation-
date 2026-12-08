# EMA Hourly Continuation — GLMR/USDT P21_89

**Symbol:** GLMR/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 505 |
| net_profit_factor | 0.4836 |
| net_win_rate | 0.4238 |
| gross_profit_factor | 0.7644 |
| gross_win_rate | 0.4297 |
| sharpe_ratio | -6.7996 |
| sortino_ratio | -2.9030 |
| max_drawdown | 0.8572 |
| cagr | -0.7552 |
| net_avg_win | 37.3999 |
| net_avg_loss | -56.8691 |
| avg_hold_time_bars | 8.9545 |
| exposure | 0.3768 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
