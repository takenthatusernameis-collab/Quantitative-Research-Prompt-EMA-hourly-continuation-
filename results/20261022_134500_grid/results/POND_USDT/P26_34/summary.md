# EMA Hourly Continuation — POND/USDT P26_34

**Symbol:** POND/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 633 |
| net_profit_factor | 0.1961 |
| net_win_rate | 0.3160 |
| gross_profit_factor | 0.6379 |
| gross_win_rate | 0.3523 |
| sharpe_ratio | -14.6146 |
| sortino_ratio | -7.1529 |
| max_drawdown | 0.9941 |
| cagr | -0.9764 |
| net_avg_win | 12.1228 |
| net_avg_loss | -28.5576 |
| avg_hold_time_bars | 2.8341 |
| exposure | 0.1495 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
