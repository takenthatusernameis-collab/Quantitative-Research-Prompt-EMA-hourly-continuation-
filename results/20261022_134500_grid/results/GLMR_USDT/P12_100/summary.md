# EMA Hourly Continuation — GLMR/USDT P12_100

**Symbol:** GLMR/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 405 |
| net_profit_factor | 0.4684 |
| net_win_rate | 0.4049 |
| gross_profit_factor | 0.6832 |
| gross_win_rate | 0.4074 |
| sharpe_ratio | -6.1929 |
| sortino_ratio | -2.3643 |
| max_drawdown | 0.7958 |
| cagr | -0.6772 |
| net_avg_win | 42.3006 |
| net_avg_loss | -61.4608 |
| avg_hold_time_bars | 17.7160 |
| exposure | 0.5979 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
