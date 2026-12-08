# EMA Hourly Continuation — GODS/USDT P8_20

**Symbol:** GODS/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 676 |
| net_profit_factor | 0.3141 |
| net_win_rate | 0.4201 |
| gross_profit_factor | 0.8289 |
| gross_win_rate | 0.4911 |
| sharpe_ratio | -10.8731 |
| sortino_ratio | -5.4328 |
| max_drawdown | 0.9792 |
| cagr | -0.9372 |
| net_avg_win | 15.7574 |
| net_avg_loss | -36.3507 |
| avg_hold_time_bars | 4.2530 |
| exposure | 0.2396 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
