# EMA Hourly Continuation — MAPO/USDT P34_50

**Symbol:** MAPO/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 439 |
| net_profit_factor | 0.1056 |
| net_win_rate | 0.2369 |
| gross_profit_factor | 0.7095 |
| gross_win_rate | 0.3075 |
| sharpe_ratio | -16.1698 |
| sortino_ratio | -7.2567 |
| max_drawdown | 0.9963 |
| cagr | -0.9833 |
| net_avg_win | 11.3067 |
| net_avg_loss | -33.2514 |
| avg_hold_time_bars | 3.4419 |
| exposure | 0.1259 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
