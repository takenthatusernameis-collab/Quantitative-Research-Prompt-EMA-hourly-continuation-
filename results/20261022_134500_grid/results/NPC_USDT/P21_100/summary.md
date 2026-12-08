# EMA Hourly Continuation — NPC/USDT P21_100

**Symbol:** NPC/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 371 |
| net_profit_factor | 0.6769 |
| net_win_rate | 0.4771 |
| gross_profit_factor | 0.9242 |
| gross_win_rate | 0.4825 |
| sharpe_ratio | -3.1450 |
| sortino_ratio | -1.1540 |
| max_drawdown | 0.5640 |
| cagr | -0.4243 |
| net_avg_win | 62.7942 |
| net_avg_loss | -84.6417 |
| avg_hold_time_bars | 11.0135 |
| exposure | 0.3405 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
