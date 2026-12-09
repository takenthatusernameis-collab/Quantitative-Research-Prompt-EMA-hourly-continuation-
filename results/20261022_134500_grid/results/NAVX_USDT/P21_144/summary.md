# EMA Hourly Continuation — NAVX/USDT P21_144

**Symbol:** NAVX/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 273 |
| net_profit_factor | 0.4840 |
| net_win_rate | 0.4139 |
| gross_profit_factor | 0.7002 |
| gross_win_rate | 0.4249 |
| sharpe_ratio | -4.5862 |
| sortino_ratio | -1.4389 |
| max_drawdown | 0.6221 |
| cagr | -0.4938 |
| net_avg_win | 50.3400 |
| net_avg_loss | -73.4537 |
| avg_hold_time_bars | 23.1099 |
| exposure | 0.5258 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
