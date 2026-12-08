# EMA Hourly Continuation — MAVIA/USDT P21_55

**Symbol:** MAVIA/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 587 |
| net_profit_factor | 0.4995 |
| net_win_rate | 0.4446 |
| gross_profit_factor | 0.8973 |
| gross_win_rate | 0.4583 |
| sharpe_ratio | -7.5166 |
| sortino_ratio | -3.4679 |
| max_drawdown | 0.9098 |
| cagr | -0.8165 |
| net_avg_win | 34.4862 |
| net_avg_loss | -55.2769 |
| avg_hold_time_bars | 5.9744 |
| exposure | 0.2923 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
