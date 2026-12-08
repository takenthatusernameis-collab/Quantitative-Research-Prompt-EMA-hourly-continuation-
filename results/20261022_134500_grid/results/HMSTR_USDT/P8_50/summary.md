# EMA Hourly Continuation — HMSTR/USDT P8_50

**Symbol:** HMSTR/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 488 |
| net_profit_factor | 0.4750 |
| net_win_rate | 0.4426 |
| gross_profit_factor | 0.8078 |
| gross_win_rate | 0.4529 |
| sharpe_ratio | -6.5255 |
| sortino_ratio | -2.7609 |
| max_drawdown | 0.8448 |
| cagr | -0.7351 |
| net_avg_win | 35.0987 |
| net_avg_loss | -58.6770 |
| avg_hold_time_bars | 13.9734 |
| exposure | 0.5683 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
