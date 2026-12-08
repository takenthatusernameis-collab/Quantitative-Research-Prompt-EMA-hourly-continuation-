# EMA Hourly Continuation — WELL/USDT P26_55

**Symbol:** WELL/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 426 |
| net_profit_factor | 0.4270 |
| net_win_rate | 0.4343 |
| gross_profit_factor | 0.8019 |
| gross_win_rate | 0.4624 |
| sharpe_ratio | -6.8990 |
| sortino_ratio | -2.7235 |
| max_drawdown | 0.8463 |
| cagr | -0.7394 |
| net_avg_win | 33.8970 |
| net_avg_loss | -60.9385 |
| avg_hold_time_bars | 6.4108 |
| exposure | 0.2276 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
