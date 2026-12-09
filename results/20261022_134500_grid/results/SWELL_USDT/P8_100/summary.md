# EMA Hourly Continuation — SWELL/USDT P8_100

**Symbol:** SWELL/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 519 |
| net_profit_factor | 0.4764 |
| net_win_rate | 0.3911 |
| gross_profit_factor | 0.7180 |
| gross_win_rate | 0.4008 |
| sharpe_ratio | -7.6306 |
| sortino_ratio | -3.2831 |
| max_drawdown | 0.8977 |
| cagr | -0.7980 |
| net_avg_win | 39.8094 |
| net_avg_loss | -53.6809 |
| avg_hold_time_bars | 12.7534 |
| exposure | 0.5516 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
