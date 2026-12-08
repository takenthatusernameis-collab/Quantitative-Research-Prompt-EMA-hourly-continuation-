# EMA Hourly Continuation — NPC/USDT P20_26

**Symbol:** NPC/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 589 |
| net_profit_factor | 0.3561 |
| net_win_rate | 0.3973 |
| gross_profit_factor | 0.7497 |
| gross_win_rate | 0.4160 |
| sharpe_ratio | -10.8507 |
| sortino_ratio | -5.0812 |
| max_drawdown | 0.9717 |
| cagr | -0.9239 |
| net_avg_win | 22.9396 |
| net_avg_loss | -42.4633 |
| avg_hold_time_bars | 2.3260 |
| exposure | 0.1142 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
