# EMA Hourly Continuation — PEAQ/USDT P21_34

**Symbol:** PEAQ/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 561 |
| net_profit_factor | 0.4247 |
| net_win_rate | 0.4403 |
| gross_profit_factor | 0.7918 |
| gross_win_rate | 0.4545 |
| sharpe_ratio | -8.1492 |
| sortino_ratio | -3.6725 |
| max_drawdown | 0.9195 |
| cagr | -0.8411 |
| net_avg_win | 27.4793 |
| net_avg_loss | -50.8991 |
| avg_hold_time_bars | 3.4635 |
| exposure | 0.1619 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
