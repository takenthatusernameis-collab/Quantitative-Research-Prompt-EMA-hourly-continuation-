# EMA Hourly Continuation — NPC/USDT P26_100

**Symbol:** NPC/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 366 |
| net_profit_factor | 0.6833 |
| net_win_rate | 0.4836 |
| gross_profit_factor | 0.9364 |
| gross_win_rate | 0.4918 |
| sharpe_ratio | -2.8890 |
| sortino_ratio | -1.0541 |
| max_drawdown | 0.5260 |
| cagr | -0.3934 |
| net_avg_win | 60.4399 |
| net_avg_loss | -82.8309 |
| avg_hold_time_bars | 9.5027 |
| exposure | 0.2898 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
