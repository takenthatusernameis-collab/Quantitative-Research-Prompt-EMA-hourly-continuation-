# EMA Hourly Continuation — ZEUS/USDT P34_89

**Symbol:** ZEUS/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 580 |
| net_profit_factor | 0.4917 |
| net_win_rate | 0.3603 |
| gross_profit_factor | 0.6992 |
| gross_win_rate | 0.3621 |
| sharpe_ratio | -9.3828 |
| sortino_ratio | -4.3042 |
| max_drawdown | 0.9435 |
| cagr | -0.8728 |
| net_avg_win | 43.5454 |
| net_avg_loss | -49.8864 |
| avg_hold_time_bars | 4.9552 |
| exposure | 0.2395 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
