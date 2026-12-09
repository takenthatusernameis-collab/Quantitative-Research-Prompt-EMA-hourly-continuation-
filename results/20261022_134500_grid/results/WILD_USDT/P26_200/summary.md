# EMA Hourly Continuation — WILD/USDT P26_200

**Symbol:** WILD/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 52 |
| net_profit_factor | 1.2300 |
| net_win_rate | 0.5962 |
| gross_profit_factor | 1.4635 |
| gross_win_rate | 0.5962 |
| sharpe_ratio | 0.6366 |
| sortino_ratio | 0.0917 |
| max_drawdown | 0.0380 |
| cagr | 0.0375 |
| net_avg_win | 89.2779 |
| net_avg_loss | -107.1516 |
| avg_hold_time_bars | 205.0577 |
| exposure | 0.8886 |

Decision label: exploratory signal


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
