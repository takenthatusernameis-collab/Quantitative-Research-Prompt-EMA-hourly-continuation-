# EMA Hourly Continuation — COQ/USDT P12_100

**Symbol:** COQ/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 439 |
| net_profit_factor | 0.5337 |
| net_win_rate | 0.3986 |
| gross_profit_factor | 0.7178 |
| gross_win_rate | 0.3986 |
| sharpe_ratio | -6.2607 |
| sortino_ratio | -2.4962 |
| max_drawdown | 0.8076 |
| cagr | -0.6942 |
| net_avg_win | 52.4928 |
| net_avg_loss | -65.2022 |
| avg_hold_time_bars | 15.7768 |
| exposure | 0.5772 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
