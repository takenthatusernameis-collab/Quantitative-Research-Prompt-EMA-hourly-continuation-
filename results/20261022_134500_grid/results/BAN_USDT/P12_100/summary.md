# EMA Hourly Continuation — BAN/USDT P12_100

**Symbol:** BAN/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 394 |
| net_profit_factor | 0.4573 |
| net_win_rate | 0.4061 |
| gross_profit_factor | 0.7590 |
| gross_win_rate | 0.4340 |
| sharpe_ratio | -6.6215 |
| sortino_ratio | -2.4872 |
| max_drawdown | 0.8155 |
| cagr | -0.7000 |
| net_avg_win | 42.5363 |
| net_avg_loss | -63.6049 |
| avg_hold_time_bars | 16.4340 |
| exposure | 0.5396 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
