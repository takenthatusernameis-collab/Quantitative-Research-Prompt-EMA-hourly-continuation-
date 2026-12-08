# EMA Hourly Continuation — ORAI/USDT P34_100

**Symbol:** ORAI/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 368 |
| net_profit_factor | 0.6270 |
| net_win_rate | 0.4484 |
| gross_profit_factor | 0.8967 |
| gross_win_rate | 0.4592 |
| sharpe_ratio | -4.0684 |
| sortino_ratio | -1.4874 |
| max_drawdown | 0.6452 |
| cagr | -0.5044 |
| net_avg_win | 62.9327 |
| net_avg_loss | -81.5799 |
| avg_hold_time_bars | 8.8995 |
| exposure | 0.2729 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
