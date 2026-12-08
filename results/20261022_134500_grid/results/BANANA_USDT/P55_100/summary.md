# EMA Hourly Continuation — BANANA/USDT P55_100

**Symbol:** BANANA/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 352 |
| net_profit_factor | 0.5966 |
| net_win_rate | 0.4716 |
| gross_profit_factor | 1.0376 |
| gross_win_rate | 0.4972 |
| sharpe_ratio | -4.4852 |
| sortino_ratio | -1.6047 |
| max_drawdown | 0.6642 |
| cagr | -0.5342 |
| net_avg_win | 58.0755 |
| net_avg_loss | -86.8754 |
| avg_hold_time_bars | 6.2500 |
| exposure | 0.1819 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
