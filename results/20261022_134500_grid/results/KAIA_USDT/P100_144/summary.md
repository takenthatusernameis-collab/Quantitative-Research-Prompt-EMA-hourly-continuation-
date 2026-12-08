# EMA Hourly Continuation — KAIA/USDT P100_144

**Symbol:** KAIA/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 292 |
| net_profit_factor | 0.3234 |
| net_win_rate | 0.4349 |
| gross_profit_factor | 0.8601 |
| gross_win_rate | 0.4760 |
| sharpe_ratio | -6.8528 |
| sortino_ratio | -2.2602 |
| max_drawdown | 0.7951 |
| cagr | -0.6807 |
| net_avg_win | 29.8600 |
| net_avg_loss | -71.0620 |
| avg_hold_time_bars | 4.1404 |
| exposure | 0.0999 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
