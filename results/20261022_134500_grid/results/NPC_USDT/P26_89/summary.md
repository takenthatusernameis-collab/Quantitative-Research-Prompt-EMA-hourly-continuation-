# EMA Hourly Continuation — NPC/USDT P26_89

**Symbol:** NPC/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 383 |
| net_profit_factor | 0.6953 |
| net_win_rate | 0.4935 |
| gross_profit_factor | 0.9906 |
| gross_win_rate | 0.5013 |
| sharpe_ratio | -3.0026 |
| sortino_ratio | -1.1247 |
| max_drawdown | 0.5593 |
| cagr | -0.4132 |
| net_avg_win | 62.5691 |
| net_avg_loss | -87.6690 |
| avg_hold_time_bars | 8.0183 |
| exposure | 0.2559 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
