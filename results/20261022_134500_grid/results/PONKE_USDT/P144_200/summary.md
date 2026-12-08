# EMA Hourly Continuation — PONKE/USDT P144_200

**Symbol:** PONKE/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 275 |
| net_profit_factor | 0.4156 |
| net_win_rate | 0.3745 |
| gross_profit_factor | 0.7004 |
| gross_win_rate | 0.3855 |
| sharpe_ratio | -6.6789 |
| sortino_ratio | -2.0946 |
| max_drawdown | 0.7701 |
| cagr | -0.6505 |
| net_avg_win | 52.8703 |
| net_avg_loss | -76.1864 |
| avg_hold_time_bars | 4.2145 |
| exposure | 0.0958 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
