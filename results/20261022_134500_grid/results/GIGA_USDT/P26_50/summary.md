# EMA Hourly Continuation — GIGA/USDT P26_50

**Symbol:** GIGA/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 517 |
| net_profit_factor | 0.4967 |
| net_win_rate | 0.4159 |
| gross_profit_factor | 0.8295 |
| gross_win_rate | 0.4294 |
| sharpe_ratio | -7.6229 |
| sortino_ratio | -3.3052 |
| max_drawdown | 0.8940 |
| cagr | -0.7954 |
| net_avg_win | 40.7628 |
| net_avg_loss | -58.4304 |
| avg_hold_time_bars | 4.4391 |
| exposure | 0.1897 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
