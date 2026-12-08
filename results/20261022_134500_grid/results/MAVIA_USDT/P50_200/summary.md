# EMA Hourly Continuation — MAVIA/USDT P50_200

**Symbol:** MAVIA/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 244 |
| net_profit_factor | 0.6845 |
| net_win_rate | 0.4918 |
| gross_profit_factor | 0.9848 |
| gross_win_rate | 0.4959 |
| sharpe_ratio | -2.4833 |
| sortino_ratio | -0.7419 |
| max_drawdown | 0.3818 |
| cagr | -0.2961 |
| net_avg_win | 69.0348 |
| net_avg_loss | -97.5975 |
| avg_hold_time_bars | 17.9180 |
| exposure | 0.3643 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
