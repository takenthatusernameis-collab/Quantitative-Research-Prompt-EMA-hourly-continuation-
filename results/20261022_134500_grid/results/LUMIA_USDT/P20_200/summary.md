# EMA Hourly Continuation — LUMIA/USDT P20_200

**Symbol:** LUMIA/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 195 |
| net_profit_factor | 0.8076 |
| net_win_rate | 0.5128 |
| gross_profit_factor | 1.0785 |
| gross_win_rate | 0.5231 |
| sharpe_ratio | -1.0998 |
| sortino_ratio | -0.2961 |
| max_drawdown | 0.2482 |
| cagr | -0.1292 |
| net_avg_win | 73.0187 |
| net_avg_loss | -95.1678 |
| avg_hold_time_bars | 41.9077 |
| exposure | 0.6754 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
