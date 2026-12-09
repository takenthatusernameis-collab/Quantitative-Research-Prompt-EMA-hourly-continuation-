# EMA Hourly Continuation — WILD/USDT P34_200

**Symbol:** WILD/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 47 |
| net_profit_factor | 1.1602 |
| net_win_rate | 0.5745 |
| gross_profit_factor | 1.4625 |
| gross_win_rate | 0.5957 |
| sharpe_ratio | 0.4361 |
| sortino_ratio | 0.0595 |
| max_drawdown | 0.0540 |
| cagr | 0.0237 |
| net_avg_win | 87.4333 |
| net_avg_loss | -101.7356 |
| avg_hold_time_bars | 222.7447 |
| exposure | 0.8724 |

Decision label: exploratory signal


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
