# EMA Hourly Continuation — GLMR/USDT P20_89

**Symbol:** GLMR/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 508 |
| net_profit_factor | 0.4910 |
| net_win_rate | 0.4272 |
| gross_profit_factor | 0.7760 |
| gross_win_rate | 0.4331 |
| sharpe_ratio | -6.6379 |
| sortino_ratio | -2.8441 |
| max_drawdown | 0.8512 |
| cagr | -0.7477 |
| net_avg_win | 37.7178 |
| net_avg_loss | -57.2814 |
| avg_hold_time_bars | 9.1398 |
| exposure | 0.3869 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
