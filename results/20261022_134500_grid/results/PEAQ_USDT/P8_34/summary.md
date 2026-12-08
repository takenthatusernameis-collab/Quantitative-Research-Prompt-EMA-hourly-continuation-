# EMA Hourly Continuation — PEAQ/USDT P8_34

**Symbol:** PEAQ/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 713 |
| net_profit_factor | 0.5791 |
| net_win_rate | 0.4670 |
| gross_profit_factor | 0.9115 |
| gross_win_rate | 0.4712 |
| sharpe_ratio | -6.4810 |
| sortino_ratio | -3.2855 |
| max_drawdown | 0.8963 |
| cagr | -0.7959 |
| net_avg_win | 36.6290 |
| net_avg_loss | -55.4307 |
| avg_hold_time_bars | 5.9734 |
| exposure | 0.3549 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
