# EMA Hourly Continuation — NIM/USDT P89_100

**Symbol:** NIM/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 288 |
| net_profit_factor | 0.1357 |
| net_win_rate | 0.2222 |
| gross_profit_factor | 0.3579 |
| gross_win_rate | 0.2361 |
| sharpe_ratio | -12.3215 |
| sortino_ratio | -4.2707 |
| max_drawdown | 0.9580 |
| cagr | -0.8981 |
| net_avg_win | 23.4931 |
| net_avg_loss | -49.4495 |
| avg_hold_time_bars | 5.3403 |
| exposure | 0.1271 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
