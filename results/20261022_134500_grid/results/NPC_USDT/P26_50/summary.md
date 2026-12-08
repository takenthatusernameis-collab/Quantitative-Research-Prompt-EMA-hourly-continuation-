# EMA Hourly Continuation — NPC/USDT P26_50

**Symbol:** NPC/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 455 |
| net_profit_factor | 0.5247 |
| net_win_rate | 0.4549 |
| gross_profit_factor | 0.8387 |
| gross_win_rate | 0.4615 |
| sharpe_ratio | -5.6492 |
| sortino_ratio | -2.3028 |
| max_drawdown | 0.7832 |
| cagr | -0.6705 |
| net_avg_win | 41.6764 |
| net_avg_loss | -66.2948 |
| avg_hold_time_bars | 4.0857 |
| exposure | 0.1549 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
