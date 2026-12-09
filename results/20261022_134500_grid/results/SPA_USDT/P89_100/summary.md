# EMA Hourly Continuation — SPA/USDT P89_100

**Symbol:** SPA/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 382 |
| net_profit_factor | 0.1289 |
| net_win_rate | 0.2958 |
| gross_profit_factor | 0.4781 |
| gross_win_rate | 0.3560 |
| sharpe_ratio | -12.1991 |
| sortino_ratio | -4.7726 |
| max_drawdown | 0.9656 |
| cagr | -0.9145 |
| net_avg_win | 12.6394 |
| net_avg_loss | -41.2044 |
| avg_hold_time_bars | 3.9319 |
| exposure | 0.1252 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
