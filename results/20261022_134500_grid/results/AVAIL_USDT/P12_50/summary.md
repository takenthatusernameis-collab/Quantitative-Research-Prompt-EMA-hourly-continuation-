# EMA Hourly Continuation — AVAIL/USDT P12_50

**Symbol:** AVAIL/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 608 |
| net_profit_factor | 0.3582 |
| net_win_rate | 0.3980 |
| gross_profit_factor | 0.7217 |
| gross_win_rate | 0.4161 |
| sharpe_ratio | -10.4492 |
| sortino_ratio | -4.8855 |
| max_drawdown | 0.9676 |
| cagr | -0.9182 |
| net_avg_win | 22.3123 |
| net_avg_loss | -41.1904 |
| avg_hold_time_bars | 7.1875 |
| exposure | 0.3642 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
