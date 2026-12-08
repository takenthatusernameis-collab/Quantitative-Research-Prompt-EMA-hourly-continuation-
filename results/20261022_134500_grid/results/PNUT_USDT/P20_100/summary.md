# EMA Hourly Continuation — PNUT/USDT P20_100

**Symbol:** PNUT/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 388 |
| net_profit_factor | 0.4746 |
| net_win_rate | 0.3943 |
| gross_profit_factor | 0.7480 |
| gross_win_rate | 0.4098 |
| sharpe_ratio | -6.7576 |
| sortino_ratio | -2.5241 |
| max_drawdown | 0.8199 |
| cagr | -0.7050 |
| net_avg_win | 48.0939 |
| net_avg_loss | -65.9823 |
| avg_hold_time_bars | 13.4098 |
| exposure | 0.4300 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
