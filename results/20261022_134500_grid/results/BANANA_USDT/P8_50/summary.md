# EMA Hourly Continuation — BANANA/USDT P8_50

**Symbol:** BANANA/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 552 |
| net_profit_factor | 0.5481 |
| net_win_rate | 0.4529 |
| gross_profit_factor | 0.9130 |
| gross_win_rate | 0.4692 |
| sharpe_ratio | -6.5116 |
| sortino_ratio | -2.8993 |
| max_drawdown | 0.8571 |
| cagr | -0.7557 |
| net_avg_win | 41.5796 |
| net_avg_loss | -62.8019 |
| avg_hold_time_bars | 11.1033 |
| exposure | 0.5067 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
