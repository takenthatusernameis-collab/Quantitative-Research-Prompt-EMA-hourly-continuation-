# EMA Hourly Continuation — NAVX/USDT P50_100

**Symbol:** NAVX/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 381 |
| net_profit_factor | 0.2785 |
| net_win_rate | 0.3360 |
| gross_profit_factor | 0.4885 |
| gross_win_rate | 0.3412 |
| sharpe_ratio | -9.2700 |
| sortino_ratio | -3.4893 |
| max_drawdown | 0.9012 |
| cagr | -0.8123 |
| net_avg_win | 27.1058 |
| net_avg_loss | -49.2432 |
| avg_hold_time_bars | 6.6037 |
| exposure | 0.2097 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
