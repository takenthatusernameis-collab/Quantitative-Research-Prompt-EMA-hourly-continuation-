# EMA Hourly Continuation — MAPO/USDT P21_55

**Symbol:** MAPO/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 436 |
| net_profit_factor | 0.2104 |
| net_win_rate | 0.3005 |
| gross_profit_factor | 0.8335 |
| gross_win_rate | 0.3555 |
| sharpe_ratio | -13.5231 |
| sortino_ratio | -5.6717 |
| max_drawdown | 0.9873 |
| cagr | -0.9584 |
| net_avg_win | 20.0799 |
| net_avg_loss | -40.9907 |
| avg_hold_time_bars | 8.0344 |
| exposure | 0.2919 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
