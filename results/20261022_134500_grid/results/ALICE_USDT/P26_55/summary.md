# EMA Hourly Continuation — ALICE/USDT P26_55

**Symbol:** ALICE/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 525 |
| net_profit_factor | 0.4916 |
| net_win_rate | 0.4457 |
| gross_profit_factor | 0.8823 |
| gross_win_rate | 0.4610 |
| sharpe_ratio | -7.3614 |
| sortino_ratio | -3.2432 |
| max_drawdown | 0.8807 |
| cagr | -0.7882 |
| net_avg_win | 36.3963 |
| net_avg_loss | -59.5318 |
| avg_hold_time_bars | 4.3371 |
| exposure | 0.1898 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
