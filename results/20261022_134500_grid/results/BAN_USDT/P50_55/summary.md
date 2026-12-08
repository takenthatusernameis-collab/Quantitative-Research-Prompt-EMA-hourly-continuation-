# EMA Hourly Continuation — BAN/USDT P50_55

**Symbol:** BAN/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 499 |
| net_profit_factor | 0.1874 |
| net_win_rate | 0.3287 |
| gross_profit_factor | 0.5432 |
| gross_win_rate | 0.3888 |
| sharpe_ratio | -13.8203 |
| sortino_ratio | -6.1243 |
| max_drawdown | 0.9904 |
| cagr | -0.9658 |
| net_avg_win | 13.9251 |
| net_avg_loss | -36.3743 |
| avg_hold_time_bars | 3.1543 |
| exposure | 0.1312 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
