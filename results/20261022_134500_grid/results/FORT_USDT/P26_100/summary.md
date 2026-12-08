# EMA Hourly Continuation — FORT/USDT P26_100

**Symbol:** FORT/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 385 |
| net_profit_factor | 0.4879 |
| net_win_rate | 0.4078 |
| gross_profit_factor | 0.7623 |
| gross_win_rate | 0.4156 |
| sharpe_ratio | -6.1121 |
| sortino_ratio | -2.2809 |
| max_drawdown | 0.7769 |
| cagr | -0.6586 |
| net_avg_win | 46.9230 |
| net_avg_loss | -66.2247 |
| avg_hold_time_bars | 10.3481 |
| exposure | 0.3293 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
