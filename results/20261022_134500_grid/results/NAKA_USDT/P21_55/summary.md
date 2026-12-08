# EMA Hourly Continuation — NAKA/USDT P21_55

**Symbol:** NAKA/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 449 |
| net_profit_factor | 0.4862 |
| net_win_rate | 0.4276 |
| gross_profit_factor | 0.8771 |
| gross_win_rate | 0.4454 |
| sharpe_ratio | -7.6067 |
| sortino_ratio | -3.0198 |
| max_drawdown | 0.8890 |
| cagr | -0.7908 |
| net_avg_win | 43.4997 |
| net_avg_loss | -66.8431 |
| avg_hold_time_bars | 6.8998 |
| exposure | 0.2582 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
