# EMA Hourly Continuation — BAN/USDT P20_34

**Symbol:** BAN/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 610 |
| net_profit_factor | 0.3190 |
| net_win_rate | 0.3934 |
| gross_profit_factor | 0.6764 |
| gross_win_rate | 0.4311 |
| sharpe_ratio | -11.2773 |
| sortino_ratio | -5.3674 |
| max_drawdown | 0.9762 |
| cagr | -0.9327 |
| net_avg_win | 19.0318 |
| net_avg_loss | -38.7015 |
| avg_hold_time_bars | 3.9361 |
| exposure | 0.2001 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
