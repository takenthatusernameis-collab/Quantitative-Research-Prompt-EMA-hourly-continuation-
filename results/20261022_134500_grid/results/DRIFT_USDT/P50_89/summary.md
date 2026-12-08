# EMA Hourly Continuation — DRIFT/USDT P50_89

**Symbol:** DRIFT/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 348 |
| net_profit_factor | 0.4984 |
| net_win_rate | 0.4138 |
| gross_profit_factor | 0.8020 |
| gross_win_rate | 0.4339 |
| sharpe_ratio | -5.9655 |
| sortino_ratio | -2.1348 |
| max_drawdown | 0.7526 |
| cagr | -0.6369 |
| net_avg_win | 51.7859 |
| net_avg_loss | -73.3385 |
| avg_hold_time_bars | 5.4138 |
| exposure | 0.1570 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
