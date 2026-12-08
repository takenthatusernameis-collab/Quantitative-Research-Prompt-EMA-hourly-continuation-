# EMA Hourly Continuation — NPC/USDT P89_100

**Symbol:** NPC/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 293 |
| net_profit_factor | 0.3605 |
| net_win_rate | 0.4096 |
| gross_profit_factor | 0.8070 |
| gross_win_rate | 0.4471 |
| sharpe_ratio | -7.0559 |
| sortino_ratio | -2.3243 |
| max_drawdown | 0.8048 |
| cagr | -0.6928 |
| net_avg_win | 37.6442 |
| net_avg_loss | -72.4376 |
| avg_hold_time_bars | 2.4949 |
| exposure | 0.0609 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
