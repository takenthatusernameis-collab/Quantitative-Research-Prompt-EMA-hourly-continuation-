# EMA Hourly Continuation — PEAQ/USDT P50_200

**Symbol:** PEAQ/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 206 |
| net_profit_factor | 0.7061 |
| net_win_rate | 0.4757 |
| gross_profit_factor | 0.9032 |
| gross_win_rate | 0.4806 |
| sharpe_ratio | -2.0260 |
| sortino_ratio | -0.5569 |
| max_drawdown | 0.3768 |
| cagr | -0.2308 |
| net_avg_win | 74.0298 |
| net_avg_loss | -95.1349 |
| avg_hold_time_bars | 20.8107 |
| exposure | 0.3573 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
