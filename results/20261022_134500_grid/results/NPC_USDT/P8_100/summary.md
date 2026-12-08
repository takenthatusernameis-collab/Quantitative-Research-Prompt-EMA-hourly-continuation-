# EMA Hourly Continuation — NPC/USDT P8_100

**Symbol:** NPC/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 413 |
| net_profit_factor | 0.6271 |
| net_win_rate | 0.4528 |
| gross_profit_factor | 0.8288 |
| gross_win_rate | 0.4576 |
| sharpe_ratio | -3.9796 |
| sortino_ratio | -1.5342 |
| max_drawdown | 0.6396 |
| cagr | -0.5219 |
| net_avg_win | 57.1909 |
| net_avg_loss | -75.4671 |
| avg_hold_time_bars | 17.3148 |
| exposure | 0.5959 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
