# EMA Hourly Continuation — QTUM/USDT P55_89

**Symbol:** QTUM/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 298 |
| net_profit_factor | 0.4176 |
| net_win_rate | 0.4396 |
| gross_profit_factor | 0.8944 |
| gross_win_rate | 0.4530 |
| sharpe_ratio | -6.4275 |
| sortino_ratio | -2.1523 |
| max_drawdown | 0.7662 |
| cagr | -0.6493 |
| net_avg_win | 41.7068 |
| net_avg_loss | -78.3396 |
| avg_hold_time_bars | 8.4396 |
| exposure | 0.2096 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
