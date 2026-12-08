# EMA Hourly Continuation — PORTAL/USDT P26_89

**Symbol:** PORTAL/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 442 |
| net_profit_factor | 0.6388 |
| net_win_rate | 0.4819 |
| gross_profit_factor | 0.9578 |
| gross_win_rate | 0.4910 |
| sharpe_ratio | -3.9285 |
| sortino_ratio | -1.5878 |
| max_drawdown | 0.6560 |
| cagr | -0.5257 |
| net_avg_win | 53.1339 |
| net_avg_loss | -77.3708 |
| avg_hold_time_bars | 9.0045 |
| exposure | 0.3317 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
