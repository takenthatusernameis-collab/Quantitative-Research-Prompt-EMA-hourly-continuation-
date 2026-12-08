# EMA Hourly Continuation — MAVIA/USDT P55_100

**Symbol:** MAVIA/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 372 |
| net_profit_factor | 0.4287 |
| net_win_rate | 0.4194 |
| gross_profit_factor | 0.7854 |
| gross_win_rate | 0.4328 |
| sharpe_ratio | -6.8438 |
| sortino_ratio | -2.5363 |
| max_drawdown | 0.8170 |
| cagr | -0.7106 |
| net_avg_win | 39.2939 |
| net_avg_loss | -66.2028 |
| avg_hold_time_bars | 5.8414 |
| exposure | 0.1811 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
