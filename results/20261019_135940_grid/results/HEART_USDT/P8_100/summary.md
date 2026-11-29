# EMA Hourly Continuation — HEART/USDT P8_100

**Symbol:** HEART/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 566 |
| net_profit_factor | 0.5700 |
| net_win_rate | 0.4505 |
| gross_profit_factor | 0.7718 |
| gross_win_rate | 0.4505 |
| sharpe_ratio | -3.8371 |
| sortino_ratio | -1.2784 |
| max_drawdown | 0.7936 |
| cagr | -0.4604 |
| net_avg_win | 40.9363 |
| net_avg_loss | -58.8891 |
| avg_hold_time_bars | 25.5689 |
| exposure | 0.6578 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
