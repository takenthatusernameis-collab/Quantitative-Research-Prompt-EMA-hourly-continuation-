# EMA Hourly Continuation — NPC/USDT P21_26

**Symbol:** NPC/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 566 |
| net_profit_factor | 0.3390 |
| net_win_rate | 0.3958 |
| gross_profit_factor | 0.7469 |
| gross_win_rate | 0.4170 |
| sharpe_ratio | -10.8933 |
| sortino_ratio | -5.0090 |
| max_drawdown | 0.9711 |
| cagr | -0.9230 |
| net_avg_win | 22.2119 |
| net_avg_loss | -42.9156 |
| avg_hold_time_bars | 2.3074 |
| exposure | 0.1088 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
