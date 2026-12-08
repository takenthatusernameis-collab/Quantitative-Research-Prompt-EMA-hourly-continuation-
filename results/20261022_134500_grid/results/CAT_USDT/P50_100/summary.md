# EMA Hourly Continuation — CAT/USDT P50_100

**Symbol:** CAT/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 377 |
| net_profit_factor | 0.4562 |
| net_win_rate | 0.4164 |
| gross_profit_factor | 0.7374 |
| gross_win_rate | 0.4191 |
| sharpe_ratio | -6.5200 |
| sortino_ratio | -2.4326 |
| max_drawdown | 0.7968 |
| cagr | -0.6854 |
| net_avg_win | 42.4734 |
| net_avg_loss | -66.4424 |
| avg_hold_time_bars | 6.4164 |
| exposure | 0.2016 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
