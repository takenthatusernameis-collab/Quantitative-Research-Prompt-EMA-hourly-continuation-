# EMA Hourly Continuation — GODS/USDT P21_55

**Symbol:** GODS/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 404 |
| net_profit_factor | 0.4006 |
| net_win_rate | 0.4530 |
| gross_profit_factor | 0.8099 |
| gross_win_rate | 0.4752 |
| sharpe_ratio | -6.5759 |
| sortino_ratio | -2.5240 |
| max_drawdown | 0.8167 |
| cagr | -0.7086 |
| net_avg_win | 29.7776 |
| net_avg_loss | -61.5482 |
| avg_hold_time_bars | 7.2426 |
| exposure | 0.2438 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
