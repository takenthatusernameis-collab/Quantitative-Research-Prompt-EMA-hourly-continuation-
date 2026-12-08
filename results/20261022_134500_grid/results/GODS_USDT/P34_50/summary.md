# EMA Hourly Continuation — GODS/USDT P34_50

**Symbol:** GODS/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 390 |
| net_profit_factor | 0.3202 |
| net_win_rate | 0.4436 |
| gross_profit_factor | 0.8939 |
| gross_win_rate | 0.5077 |
| sharpe_ratio | -7.7976 |
| sortino_ratio | -2.9605 |
| max_drawdown | 0.8726 |
| cagr | -0.7764 |
| net_avg_win | 23.7279 |
| net_avg_loss | -59.0766 |
| avg_hold_time_bars | 4.0282 |
| exposure | 0.1309 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
