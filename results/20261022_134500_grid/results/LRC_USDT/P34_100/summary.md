# EMA Hourly Continuation — LRC/USDT P34_100

**Symbol:** LRC/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 495 |
| net_profit_factor | 0.4405 |
| net_win_rate | 0.4101 |
| gross_profit_factor | 0.7590 |
| gross_win_rate | 0.4202 |
| sharpe_ratio | -7.6525 |
| sortino_ratio | -3.2448 |
| max_drawdown | 0.8848 |
| cagr | -0.7922 |
| net_avg_win | 34.2825 |
| net_avg_loss | -54.0994 |
| avg_hold_time_bars | 6.8101 |
| exposure | 0.2809 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
