# EMA Hourly Continuation — DMTR/USDT P26_100

**Symbol:** DMTR/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 292 |
| net_profit_factor | 0.5932 |
| net_win_rate | 0.4623 |
| gross_profit_factor | 0.9117 |
| gross_win_rate | 0.4760 |
| sharpe_ratio | -3.7358 |
| sortino_ratio | -1.2156 |
| max_drawdown | 0.5692 |
| cagr | -0.4417 |
| net_avg_win | 59.4021 |
| net_avg_loss | -86.1077 |
| avg_hold_time_bars | 12.0890 |
| exposure | 0.2942 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
