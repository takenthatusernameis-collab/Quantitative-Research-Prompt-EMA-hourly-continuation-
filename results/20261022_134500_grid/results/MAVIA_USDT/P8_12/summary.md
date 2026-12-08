# EMA Hourly Continuation — MAVIA/USDT P8_12

**Symbol:** MAVIA/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1110 |
| net_profit_factor | 0.2279 |
| net_win_rate | 0.3532 |
| gross_profit_factor | 0.6481 |
| gross_win_rate | 0.3964 |
| sharpe_ratio | -19.2633 |
| sortino_ratio | -12.5557 |
| max_drawdown | 0.9999 |
| cagr | -0.9987 |
| net_avg_win | 7.5276 |
| net_avg_loss | -18.0358 |
| avg_hold_time_bars | 2.0604 |
| exposure | 0.1906 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
