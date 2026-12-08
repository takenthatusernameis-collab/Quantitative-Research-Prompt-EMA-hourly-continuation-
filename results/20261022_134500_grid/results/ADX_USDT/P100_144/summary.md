# EMA Hourly Continuation — ADX/USDT P100_144

**Symbol:** ADX/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 246 |
| net_profit_factor | 0.4469 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.1213 |
| gross_win_rate | 0.5285 |
| sharpe_ratio | -4.9891 |
| sortino_ratio | -1.4956 |
| max_drawdown | 0.6486 |
| cagr | -0.5315 |
| net_avg_win | 42.4403 |
| net_avg_loss | -94.9674 |
| avg_hold_time_bars | 4.7480 |
| exposure | 0.0973 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
