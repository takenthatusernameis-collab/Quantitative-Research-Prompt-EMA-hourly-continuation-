# EMA Hourly Continuation — POLS/USDT P26_55

**Symbol:** POLS/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 612 |
| net_profit_factor | 0.3098 |
| net_win_rate | 0.3088 |
| gross_profit_factor | 0.6014 |
| gross_win_rate | 0.3268 |
| sharpe_ratio | -13.0721 |
| sortino_ratio | -6.2270 |
| max_drawdown | 0.9851 |
| cagr | -0.9528 |
| net_avg_win | 23.3864 |
| net_avg_loss | -33.7286 |
| avg_hold_time_bars | 5.0310 |
| exposure | 0.2566 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
