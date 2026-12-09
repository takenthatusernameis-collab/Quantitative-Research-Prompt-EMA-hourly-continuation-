# EMA Hourly Continuation — AVAIL/USDT P20_50

**Symbol:** AVAIL/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 560 |
| net_profit_factor | 0.3448 |
| net_win_rate | 0.3929 |
| gross_profit_factor | 0.7234 |
| gross_win_rate | 0.4232 |
| sharpe_ratio | -10.3611 |
| sortino_ratio | -4.7068 |
| max_drawdown | 0.9608 |
| cagr | -0.9059 |
| net_avg_win | 22.9847 |
| net_avg_loss | -43.1298 |
| avg_hold_time_bars | 5.3375 |
| exposure | 0.2491 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
