# EMA Hourly Continuation — COOKIE/USDT P8_100

**Symbol:** COOKIE/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 355 |
| net_profit_factor | 0.6051 |
| net_win_rate | 0.4535 |
| gross_profit_factor | 0.8579 |
| gross_win_rate | 0.4535 |
| sharpe_ratio | -4.2427 |
| sortino_ratio | -1.5249 |
| max_drawdown | 0.6345 |
| cagr | -0.5146 |
| net_avg_win | 59.8072 |
| net_avg_loss | -82.0249 |
| avg_hold_time_bars | 22.2282 |
| exposure | 0.6576 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
