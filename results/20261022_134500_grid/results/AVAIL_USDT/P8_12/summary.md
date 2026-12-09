# EMA Hourly Continuation — AVAIL/USDT P8_12

**Symbol:** AVAIL/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 904 |
| net_profit_factor | 0.1090 |
| net_win_rate | 0.2588 |
| gross_profit_factor | 0.7142 |
| gross_win_rate | 0.3518 |
| sharpe_ratio | -22.2080 |
| sortino_ratio | -13.8022 |
| max_drawdown | 1.0000 |
| cagr | -0.9995 |
| net_avg_win | 5.2273 |
| net_avg_loss | -16.7506 |
| avg_hold_time_bars | 2.8064 |
| exposure | 0.2114 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
