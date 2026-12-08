# EMA Hourly Continuation — NATIX/USDT P20_50

**Symbol:** NATIX/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 504 |
| net_profit_factor | 0.3078 |
| net_win_rate | 0.3472 |
| gross_profit_factor | 0.6962 |
| gross_win_rate | 0.3611 |
| sharpe_ratio | -10.4526 |
| sortino_ratio | -4.4792 |
| max_drawdown | 0.9558 |
| cagr | -0.8961 |
| net_avg_win | 24.2725 |
| net_avg_loss | -41.9396 |
| avg_hold_time_bars | 5.4365 |
| exposure | 0.2283 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
