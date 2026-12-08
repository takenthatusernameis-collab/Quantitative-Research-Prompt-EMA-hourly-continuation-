# EMA Hourly Continuation — ORDER/USDT P12_50

**Symbol:** ORDER/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 543 |
| net_profit_factor | 0.5893 |
| net_win_rate | 0.4641 |
| gross_profit_factor | 0.9363 |
| gross_win_rate | 0.4807 |
| sharpe_ratio | -5.5586 |
| sortino_ratio | -2.4665 |
| max_drawdown | 0.8043 |
| cagr | -0.6924 |
| net_avg_win | 45.6113 |
| net_avg_loss | -67.0276 |
| avg_hold_time_bars | 7.7274 |
| exposure | 0.3497 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
