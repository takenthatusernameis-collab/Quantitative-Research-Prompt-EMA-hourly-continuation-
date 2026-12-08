# EMA Hourly Continuation — ALICE/USDT P12_100

**Symbol:** ALICE/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 449 |
| net_profit_factor | 0.5832 |
| net_win_rate | 0.4610 |
| gross_profit_factor | 0.8625 |
| gross_win_rate | 0.4677 |
| sharpe_ratio | -4.8061 |
| sortino_ratio | -1.9399 |
| max_drawdown | 0.7166 |
| cagr | -0.6008 |
| net_avg_win | 48.3825 |
| net_avg_loss | -70.9594 |
| avg_hold_time_bars | 13.4477 |
| exposure | 0.5032 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
