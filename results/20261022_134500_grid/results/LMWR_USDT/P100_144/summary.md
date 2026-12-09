# EMA Hourly Continuation — LMWR/USDT P100_144

**Symbol:** LMWR/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 341 |
| net_profit_factor | 0.4349 |
| net_win_rate | 0.4252 |
| gross_profit_factor | 0.7701 |
| gross_win_rate | 0.4428 |
| sharpe_ratio | -6.3604 |
| sortino_ratio | -2.2263 |
| max_drawdown | 0.8006 |
| cagr | -0.6701 |
| net_avg_win | 41.4544 |
| net_avg_loss | -70.5204 |
| avg_hold_time_bars | 6.4721 |
| exposure | 0.1839 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
