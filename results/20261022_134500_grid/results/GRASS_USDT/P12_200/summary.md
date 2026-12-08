# EMA Hourly Continuation — GRASS/USDT P12_200

**Symbol:** GRASS/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 241 |
| net_profit_factor | 0.5404 |
| net_win_rate | 0.4440 |
| gross_profit_factor | 0.7543 |
| gross_win_rate | 0.4481 |
| sharpe_ratio | -3.3878 |
| sortino_ratio | -0.9870 |
| max_drawdown | 0.5097 |
| cagr | -0.3810 |
| net_avg_win | 52.9144 |
| net_avg_loss | -78.1909 |
| avg_hold_time_bars | 35.2490 |
| exposure | 0.7079 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
