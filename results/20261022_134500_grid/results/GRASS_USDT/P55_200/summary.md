# EMA Hourly Continuation — GRASS/USDT P55_200

**Symbol:** GRASS/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 258 |
| net_profit_factor | 0.5637 |
| net_win_rate | 0.4419 |
| gross_profit_factor | 0.7803 |
| gross_win_rate | 0.4457 |
| sharpe_ratio | -3.6242 |
| sortino_ratio | -1.1039 |
| max_drawdown | 0.5243 |
| cagr | -0.4073 |
| net_avg_win | 57.9869 |
| net_avg_loss | -81.4306 |
| avg_hold_time_bars | 16.3140 |
| exposure | 0.3508 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
