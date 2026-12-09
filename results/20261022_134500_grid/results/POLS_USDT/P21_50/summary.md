# EMA Hourly Continuation — POLS/USDT P21_50

**Symbol:** POLS/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 626 |
| net_profit_factor | 0.3451 |
| net_win_rate | 0.3035 |
| gross_profit_factor | 0.6413 |
| gross_win_rate | 0.3195 |
| sharpe_ratio | -13.2907 |
| sortino_ratio | -6.3979 |
| max_drawdown | 0.9873 |
| cagr | -0.9572 |
| net_avg_win | 27.3680 |
| net_avg_loss | -34.5565 |
| avg_hold_time_bars | 5.7764 |
| exposure | 0.3013 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
