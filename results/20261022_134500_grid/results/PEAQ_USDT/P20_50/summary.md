# EMA Hourly Continuation — PEAQ/USDT P20_50

**Symbol:** PEAQ/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 518 |
| net_profit_factor | 0.5043 |
| net_win_rate | 0.4517 |
| gross_profit_factor | 0.8037 |
| gross_win_rate | 0.4614 |
| sharpe_ratio | -5.9818 |
| sortino_ratio | -2.5929 |
| max_drawdown | 0.8340 |
| cagr | -0.7132 |
| net_avg_win | 35.6219 |
| net_avg_loss | -58.1973 |
| avg_hold_time_bars | 5.1197 |
| exposure | 0.2210 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
