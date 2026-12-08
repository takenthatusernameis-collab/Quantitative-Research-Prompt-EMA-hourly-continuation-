# EMA Hourly Continuation — NPC/USDT P34_89

**Symbol:** NPC/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 352 |
| net_profit_factor | 0.7205 |
| net_win_rate | 0.5114 |
| gross_profit_factor | 1.0286 |
| gross_win_rate | 0.5114 |
| sharpe_ratio | -2.5097 |
| sortino_ratio | -0.9085 |
| max_drawdown | 0.4605 |
| cagr | -0.3456 |
| net_avg_win | 63.1118 |
| net_avg_loss | -91.6647 |
| avg_hold_time_bars | 6.8608 |
| exposure | 0.2013 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
