# EMA Hourly Continuation — SWELL/USDT P21_50

**Symbol:** SWELL/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 547 |
| net_profit_factor | 0.4766 |
| net_win_rate | 0.4059 |
| gross_profit_factor | 0.8725 |
| gross_win_rate | 0.4296 |
| sharpe_ratio | -8.5436 |
| sortino_ratio | -3.8100 |
| max_drawdown | 0.9305 |
| cagr | -0.8453 |
| net_avg_win | 37.8362 |
| net_avg_loss | -54.2274 |
| avg_hold_time_bars | 5.3985 |
| exposure | 0.2461 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
