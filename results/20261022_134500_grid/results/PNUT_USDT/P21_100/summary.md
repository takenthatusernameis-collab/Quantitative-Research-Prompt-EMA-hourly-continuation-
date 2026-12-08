# EMA Hourly Continuation — PNUT/USDT P21_100

**Symbol:** PNUT/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 376 |
| net_profit_factor | 0.5014 |
| net_win_rate | 0.4096 |
| gross_profit_factor | 0.7803 |
| gross_win_rate | 0.4255 |
| sharpe_ratio | -6.1341 |
| sortino_ratio | -2.2516 |
| max_drawdown | 0.7816 |
| cagr | -0.6632 |
| net_avg_win | 50.7612 |
| net_avg_loss | -70.2356 |
| avg_hold_time_bars | 13.6037 |
| exposure | 0.4228 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
