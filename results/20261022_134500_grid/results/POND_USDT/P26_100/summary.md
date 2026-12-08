# EMA Hourly Continuation — POND/USDT P26_100

**Symbol:** POND/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 443 |
| net_profit_factor | 0.4938 |
| net_win_rate | 0.3973 |
| gross_profit_factor | 0.7847 |
| gross_win_rate | 0.4018 |
| sharpe_ratio | -6.9986 |
| sortino_ratio | -2.8078 |
| max_drawdown | 0.8476 |
| cagr | -0.7392 |
| net_avg_win | 46.6320 |
| net_avg_loss | -62.2487 |
| avg_hold_time_bars | 9.3160 |
| exposure | 0.3439 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
