# EMA Hourly Continuation — C98/USDT P21_89

**Symbol:** C98/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 371 |
| net_profit_factor | 0.5282 |
| net_win_rate | 0.4474 |
| gross_profit_factor | 0.8306 |
| gross_win_rate | 0.4609 |
| sharpe_ratio | -4.8956 |
| sortino_ratio | -1.7948 |
| max_drawdown | 0.7093 |
| cagr | -0.5776 |
| net_avg_win | 46.7220 |
| net_avg_loss | -71.6291 |
| avg_hold_time_bars | 13.1563 |
| exposure | 0.4068 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
