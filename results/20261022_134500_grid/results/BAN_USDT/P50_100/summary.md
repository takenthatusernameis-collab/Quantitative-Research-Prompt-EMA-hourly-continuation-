# EMA Hourly Continuation — BAN/USDT P50_100

**Symbol:** BAN/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 406 |
| net_profit_factor | 0.3929 |
| net_win_rate | 0.4064 |
| gross_profit_factor | 0.7321 |
| gross_win_rate | 0.4360 |
| sharpe_ratio | -7.8717 |
| sortino_ratio | -3.0012 |
| max_drawdown | 0.8774 |
| cagr | -0.7807 |
| net_avg_win | 34.3123 |
| net_avg_loss | -59.7943 |
| avg_hold_time_bars | 6.3645 |
| exposure | 0.2153 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
