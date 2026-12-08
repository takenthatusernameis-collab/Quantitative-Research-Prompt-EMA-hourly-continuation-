# EMA Hourly Continuation — DYM/USDT P50_100

**Symbol:** DYM/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 288 |
| net_profit_factor | 0.7294 |
| net_win_rate | 0.5243 |
| gross_profit_factor | 1.1103 |
| gross_win_rate | 0.5243 |
| sharpe_ratio | -2.3124 |
| sortino_ratio | -0.7621 |
| max_drawdown | 0.4438 |
| cagr | -0.2978 |
| net_avg_win | 68.5317 |
| net_avg_loss | -103.5545 |
| avg_hold_time_bars | 8.3958 |
| exposure | 0.2015 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
