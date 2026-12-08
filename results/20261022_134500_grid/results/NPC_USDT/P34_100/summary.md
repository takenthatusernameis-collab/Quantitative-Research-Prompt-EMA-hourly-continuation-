# EMA Hourly Continuation — NPC/USDT P34_100

**Symbol:** NPC/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 334 |
| net_profit_factor | 0.6928 |
| net_win_rate | 0.4940 |
| gross_profit_factor | 0.9497 |
| gross_win_rate | 0.4940 |
| sharpe_ratio | -2.7201 |
| sortino_ratio | -0.9533 |
| max_drawdown | 0.4832 |
| cagr | -0.3636 |
| net_avg_win | 63.0854 |
| net_avg_loss | -88.9007 |
| avg_hold_time_bars | 8.3952 |
| exposure | 0.2337 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
