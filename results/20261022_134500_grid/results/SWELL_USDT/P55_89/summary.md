# EMA Hourly Continuation — SWELL/USDT P55_89

**Symbol:** SWELL/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 413 |
| net_profit_factor | 0.4786 |
| net_win_rate | 0.4189 |
| gross_profit_factor | 0.8077 |
| gross_win_rate | 0.4262 |
| sharpe_ratio | -7.0326 |
| sortino_ratio | -2.7332 |
| max_drawdown | 0.8528 |
| cagr | -0.7351 |
| net_avg_win | 44.4563 |
| net_avg_loss | -66.9595 |
| avg_hold_time_bars | 4.6199 |
| exposure | 0.1590 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
