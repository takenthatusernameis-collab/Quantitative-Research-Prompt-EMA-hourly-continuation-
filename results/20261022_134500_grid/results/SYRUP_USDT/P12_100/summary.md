# EMA Hourly Continuation — SYRUP/USDT P12_100

**Symbol:** SYRUP/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 292 |
| net_profit_factor | 0.7349 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.0197 |
| gross_win_rate | 0.5068 |
| sharpe_ratio | -2.1482 |
| sortino_ratio | -0.6923 |
| max_drawdown | 0.4299 |
| cagr | -0.2857 |
| net_avg_win | 70.5597 |
| net_avg_loss | -96.0149 |
| avg_hold_time_bars | 27.1815 |
| exposure | 0.6560 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
