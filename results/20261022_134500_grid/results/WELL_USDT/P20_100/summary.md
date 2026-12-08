# EMA Hourly Continuation — WELL/USDT P20_100

**Symbol:** WELL/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 322 |
| net_profit_factor | 0.6244 |
| net_win_rate | 0.4565 |
| gross_profit_factor | 0.9147 |
| gross_win_rate | 0.4658 |
| sharpe_ratio | -3.9556 |
| sortino_ratio | -1.3602 |
| max_drawdown | 0.5984 |
| cagr | -0.4757 |
| net_avg_win | 66.3953 |
| net_avg_loss | -89.3168 |
| avg_hold_time_bars | 16.4969 |
| exposure | 0.4427 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
