# EMA Hourly Continuation — FORT/USDT P26_50

**Symbol:** FORT/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 470 |
| net_profit_factor | 0.4206 |
| net_win_rate | 0.4170 |
| gross_profit_factor | 0.9196 |
| gross_win_rate | 0.4511 |
| sharpe_ratio | -7.4303 |
| sortino_ratio | -3.0605 |
| max_drawdown | 0.8729 |
| cagr | -0.7723 |
| net_avg_win | 32.2434 |
| net_avg_loss | -54.8317 |
| avg_hold_time_bars | 5.5809 |
| exposure | 0.2168 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
