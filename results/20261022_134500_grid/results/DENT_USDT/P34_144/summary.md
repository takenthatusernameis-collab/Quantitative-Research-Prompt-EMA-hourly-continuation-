# EMA Hourly Continuation — DENT/USDT P34_144

**Symbol:** DENT/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 449 |
| net_profit_factor | 0.4260 |
| net_win_rate | 0.3497 |
| gross_profit_factor | 0.5948 |
| gross_win_rate | 0.3541 |
| sharpe_ratio | -8.2455 |
| sortino_ratio | -3.3197 |
| max_drawdown | 0.8875 |
| cagr | -0.7963 |
| net_avg_win | 41.9244 |
| net_avg_loss | -52.9140 |
| avg_hold_time_bars | 11.6303 |
| exposure | 0.4352 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
