# EMA Hourly Continuation — ORAI/USDT P8_55

**Symbol:** ORAI/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 653 |
| net_profit_factor | 0.6288 |
| net_win_rate | 0.4533 |
| gross_profit_factor | 0.8926 |
| gross_win_rate | 0.4609 |
| sharpe_ratio | -5.5438 |
| sortino_ratio | -2.6942 |
| max_drawdown | 0.8374 |
| cagr | -0.7249 |
| net_avg_win | 47.4686 |
| net_avg_loss | -62.5878 |
| avg_hold_time_bars | 8.0781 |
| exposure | 0.4396 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
