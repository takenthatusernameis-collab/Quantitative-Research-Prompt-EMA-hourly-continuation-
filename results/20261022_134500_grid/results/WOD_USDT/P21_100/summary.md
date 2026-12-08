# EMA Hourly Continuation — WOD/USDT P21_100

**Symbol:** WOD/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 379 |
| net_profit_factor | 0.5067 |
| net_win_rate | 0.4565 |
| gross_profit_factor | 0.9292 |
| gross_win_rate | 0.4749 |
| sharpe_ratio | -5.0282 |
| sortino_ratio | -1.8294 |
| max_drawdown | 0.7254 |
| cagr | -0.6033 |
| net_avg_win | 42.6351 |
| net_avg_loss | -70.6682 |
| avg_hold_time_bars | 12.7625 |
| exposure | 0.4031 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
