# EMA Hourly Continuation — BAN/USDT P55_100

**Symbol:** BAN/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 399 |
| net_profit_factor | 0.3483 |
| net_win_rate | 0.3810 |
| gross_profit_factor | 0.6759 |
| gross_win_rate | 0.4135 |
| sharpe_ratio | -8.6589 |
| sortino_ratio | -3.2791 |
| max_drawdown | 0.9001 |
| cagr | -0.8115 |
| net_avg_win | 31.5793 |
| net_avg_loss | -55.8017 |
| avg_hold_time_bars | 5.7769 |
| exposure | 0.1921 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
