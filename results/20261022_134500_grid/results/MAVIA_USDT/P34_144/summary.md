# EMA Hourly Continuation — MAVIA/USDT P34_144

**Symbol:** MAVIA/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 324 |
| net_profit_factor | 0.5799 |
| net_win_rate | 0.4568 |
| gross_profit_factor | 0.8458 |
| gross_win_rate | 0.4568 |
| sharpe_ratio | -4.1948 |
| sortino_ratio | -1.4430 |
| max_drawdown | 0.6114 |
| cagr | -0.4971 |
| net_avg_win | 56.8777 |
| net_avg_loss | -82.4848 |
| avg_hold_time_bars | 15.2407 |
| exposure | 0.4115 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
