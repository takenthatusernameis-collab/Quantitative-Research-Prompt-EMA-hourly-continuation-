# EMA Hourly Continuation — HEART/USDT P12_26

**Symbol:** HEART/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1098 |
| net_profit_factor | 0.3724 |
| net_win_rate | 0.3862 |
| gross_profit_factor | 0.7113 |
| gross_win_rate | 0.3989 |
| sharpe_ratio | -10.9415 |
| sortino_ratio | -5.1327 |
| max_drawdown | 0.9987 |
| cagr | -0.9279 |
| net_avg_win | 13.9736 |
| net_avg_loss | -23.6072 |
| avg_hold_time_bars | 4.1248 |
| exposure | 0.2059 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
