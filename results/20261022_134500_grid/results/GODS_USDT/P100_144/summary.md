# EMA Hourly Continuation — GODS/USDT P100_144

**Symbol:** GODS/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 215 |
| net_profit_factor | 0.4582 |
| net_win_rate | 0.4791 |
| gross_profit_factor | 1.0231 |
| gross_win_rate | 0.5163 |
| sharpe_ratio | -4.3380 |
| sortino_ratio | -1.2219 |
| max_drawdown | 0.5650 |
| cagr | -0.4489 |
| net_avg_win | 45.8112 |
| net_avg_loss | -91.9397 |
| avg_hold_time_bars | 6.4884 |
| exposure | 0.1163 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
