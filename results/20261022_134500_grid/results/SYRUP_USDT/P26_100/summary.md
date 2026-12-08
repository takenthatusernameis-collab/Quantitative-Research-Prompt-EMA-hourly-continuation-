# EMA Hourly Continuation — SYRUP/USDT P26_100

**Symbol:** SYRUP/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 295 |
| net_profit_factor | 0.6970 |
| net_win_rate | 0.4949 |
| gross_profit_factor | 0.9786 |
| gross_win_rate | 0.4949 |
| sharpe_ratio | -2.5869 |
| sortino_ratio | -0.8465 |
| max_drawdown | 0.4490 |
| cagr | -0.3304 |
| net_avg_win | 66.9908 |
| net_avg_loss | -94.1816 |
| avg_hold_time_bars | 17.2000 |
| exposure | 0.4194 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
