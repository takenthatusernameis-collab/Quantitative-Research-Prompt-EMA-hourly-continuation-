# EMA Hourly Continuation — COOKIE/USDT P50_55

**Symbol:** COOKIE/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 448 |
| net_profit_factor | 0.2372 |
| net_win_rate | 0.3705 |
| gross_profit_factor | 0.7101 |
| gross_win_rate | 0.4286 |
| sharpe_ratio | -11.3609 |
| sortino_ratio | -4.7417 |
| max_drawdown | 0.9667 |
| cagr | -0.9162 |
| net_avg_win | 18.1051 |
| net_avg_loss | -44.9305 |
| avg_hold_time_bars | 2.3839 |
| exposure | 0.0890 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
