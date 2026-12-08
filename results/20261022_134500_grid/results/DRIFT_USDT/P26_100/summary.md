# EMA Hourly Continuation — DRIFT/USDT P26_100

**Symbol:** DRIFT/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 333 |
| net_profit_factor | 0.5863 |
| net_win_rate | 0.4414 |
| gross_profit_factor | 0.8334 |
| gross_win_rate | 0.4505 |
| sharpe_ratio | -4.3654 |
| sortino_ratio | -1.5264 |
| max_drawdown | 0.6465 |
| cagr | -0.5128 |
| net_avg_win | 60.4195 |
| net_avg_loss | -81.4378 |
| avg_hold_time_bars | 12.2913 |
| exposure | 0.3411 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
