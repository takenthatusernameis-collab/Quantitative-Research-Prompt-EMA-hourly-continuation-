# EMA Hourly Continuation — QTUM/USDT P100_200

**Symbol:** QTUM/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 202 |
| net_profit_factor | 0.4608 |
| net_win_rate | 0.4257 |
| gross_profit_factor | 0.8295 |
| gross_win_rate | 0.4455 |
| sharpe_ratio | -4.6635 |
| sortino_ratio | -1.2628 |
| max_drawdown | 0.5850 |
| cagr | -0.4610 |
| net_avg_win | 56.7525 |
| net_avg_loss | -91.3129 |
| avg_hold_time_bars | 11.3317 |
| exposure | 0.1908 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
