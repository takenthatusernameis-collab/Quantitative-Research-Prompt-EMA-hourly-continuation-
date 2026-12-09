# EMA Hourly Continuation — NIM/USDT P26_100

**Symbol:** NIM/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 320 |
| net_profit_factor | 0.4201 |
| net_win_rate | 0.3969 |
| gross_profit_factor | 0.7015 |
| gross_win_rate | 0.4031 |
| sharpe_ratio | -6.6084 |
| sortino_ratio | -2.2338 |
| max_drawdown | 0.7902 |
| cagr | -0.6689 |
| net_avg_win | 44.6466 |
| net_avg_loss | -69.9357 |
| avg_hold_time_bars | 15.9125 |
| exposure | 0.4209 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
