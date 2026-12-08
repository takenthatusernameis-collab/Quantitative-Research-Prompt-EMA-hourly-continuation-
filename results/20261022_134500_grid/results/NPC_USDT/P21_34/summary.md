# EMA Hourly Continuation — NPC/USDT P21_34

**Symbol:** NPC/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 540 |
| net_profit_factor | 0.4585 |
| net_win_rate | 0.4278 |
| gross_profit_factor | 0.8225 |
| gross_win_rate | 0.4407 |
| sharpe_ratio | -7.9517 |
| sortino_ratio | -3.5340 |
| max_drawdown | 0.9088 |
| cagr | -0.8243 |
| net_avg_win | 33.2664 |
| net_avg_loss | -54.2413 |
| avg_hold_time_bars | 3.0037 |
| exposure | 0.1352 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
