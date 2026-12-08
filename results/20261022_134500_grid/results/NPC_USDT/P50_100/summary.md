# EMA Hourly Continuation — NPC/USDT P50_100

**Symbol:** NPC/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 316 |
| net_profit_factor | 0.7063 |
| net_win_rate | 0.5095 |
| gross_profit_factor | 1.0353 |
| gross_win_rate | 0.5095 |
| sharpe_ratio | -2.6503 |
| sortino_ratio | -0.9025 |
| max_drawdown | 0.4615 |
| cagr | -0.3510 |
| net_avg_win | 66.7465 |
| net_avg_loss | -98.1647 |
| avg_hold_time_bars | 5.4684 |
| exposure | 0.1440 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
