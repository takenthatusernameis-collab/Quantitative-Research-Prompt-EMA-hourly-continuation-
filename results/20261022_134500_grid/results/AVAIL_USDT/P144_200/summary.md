# EMA Hourly Continuation — AVAIL/USDT P144_200

**Symbol:** AVAIL/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 192 |
| net_profit_factor | 0.2475 |
| net_win_rate | 0.3385 |
| gross_profit_factor | 0.4525 |
| gross_win_rate | 0.3438 |
| sharpe_ratio | -6.8854 |
| sortino_ratio | -1.8510 |
| max_drawdown | 0.7389 |
| cagr | -0.6050 |
| net_avg_win | 36.4273 |
| net_avg_loss | -75.3222 |
| avg_hold_time_bars | 7.5833 |
| exposure | 0.1213 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
