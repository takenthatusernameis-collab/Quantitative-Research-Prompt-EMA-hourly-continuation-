# EMA Hourly Continuation — WILD/USDT P50_100

**Symbol:** WILD/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 349 |
| net_profit_factor | 0.6100 |
| net_win_rate | 0.4470 |
| gross_profit_factor | 0.8670 |
| gross_win_rate | 0.4499 |
| sharpe_ratio | -4.2103 |
| sortino_ratio | -1.4995 |
| max_drawdown | 0.6381 |
| cagr | -0.5058 |
| net_avg_win | 62.0913 |
| net_avg_loss | -82.2708 |
| avg_hold_time_bars | 6.9026 |
| exposure | 0.2008 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
