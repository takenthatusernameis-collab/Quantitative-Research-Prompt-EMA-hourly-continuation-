# EMA Hourly Continuation — MAVIA/USDT P26_50

**Symbol:** MAVIA/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 591 |
| net_profit_factor | 0.4436 |
| net_win_rate | 0.4382 |
| gross_profit_factor | 0.8356 |
| gross_win_rate | 0.4535 |
| sharpe_ratio | -8.4975 |
| sortino_ratio | -3.9629 |
| max_drawdown | 0.9334 |
| cagr | -0.8564 |
| net_avg_win | 28.6263 |
| net_avg_loss | -50.3412 |
| avg_hold_time_bars | 4.4162 |
| exposure | 0.2175 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
