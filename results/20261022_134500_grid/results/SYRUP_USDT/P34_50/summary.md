# EMA Hourly Continuation — SYRUP/USDT P34_50

**Symbol:** SYRUP/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 470 |
| net_profit_factor | 0.4317 |
| net_win_rate | 0.4574 |
| gross_profit_factor | 0.9009 |
| gross_win_rate | 0.4915 |
| sharpe_ratio | -6.9724 |
| sortino_ratio | -2.8913 |
| max_drawdown | 0.8694 |
| cagr | -0.7596 |
| net_avg_win | 30.3937 |
| net_avg_loss | -59.3657 |
| avg_hold_time_bars | 3.4000 |
| exposure | 0.1321 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
