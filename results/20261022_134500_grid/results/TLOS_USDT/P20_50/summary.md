# EMA Hourly Continuation — TLOS/USDT P20_50

**Symbol:** TLOS/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 380 |
| net_profit_factor | 0.3601 |
| net_win_rate | 0.4105 |
| gross_profit_factor | 0.8692 |
| gross_win_rate | 0.4447 |
| sharpe_ratio | -8.6104 |
| sortino_ratio | -3.2419 |
| max_drawdown | 0.9008 |
| cagr | -0.8111 |
| net_avg_win | 32.3987 |
| net_avg_loss | -62.6511 |
| avg_hold_time_bars | 6.9421 |
| exposure | 0.2198 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
