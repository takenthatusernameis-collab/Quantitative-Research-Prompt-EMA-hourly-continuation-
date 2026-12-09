# EMA Hourly Continuation — SWELL/USDT P50_89

**Symbol:** SWELL/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 426 |
| net_profit_factor | 0.4933 |
| net_win_rate | 0.4296 |
| gross_profit_factor | 0.8202 |
| gross_win_rate | 0.4366 |
| sharpe_ratio | -6.6701 |
| sortino_ratio | -2.6383 |
| max_drawdown | 0.8341 |
| cagr | -0.7184 |
| net_avg_win | 43.8193 |
| net_avg_loss | -66.9002 |
| avg_hold_time_bars | 4.7207 |
| exposure | 0.1676 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
