# EMA Hourly Continuation — AVAIL/USDT P8_26

**Symbol:** AVAIL/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 754 |
| net_profit_factor | 0.2773 |
| net_win_rate | 0.3554 |
| gross_profit_factor | 0.6985 |
| gross_win_rate | 0.3912 |
| sharpe_ratio | -14.7032 |
| sortino_ratio | -7.8571 |
| max_drawdown | 0.9963 |
| cagr | -0.9833 |
| net_avg_win | 14.2611 |
| net_avg_loss | -28.3646 |
| avg_hold_time_bars | 5.1910 |
| exposure | 0.3262 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
