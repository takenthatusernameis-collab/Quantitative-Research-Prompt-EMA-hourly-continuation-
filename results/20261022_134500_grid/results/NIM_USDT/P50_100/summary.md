# EMA Hourly Continuation — NIM/USDT P50_100

**Symbol:** NIM/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 261 |
| net_profit_factor | 0.3258 |
| net_win_rate | 0.3525 |
| gross_profit_factor | 0.5970 |
| gross_win_rate | 0.3678 |
| sharpe_ratio | -7.4441 |
| sortino_ratio | -2.2966 |
| max_drawdown | 0.8005 |
| cagr | -0.6835 |
| net_avg_win | 41.8000 |
| net_avg_loss | -69.8447 |
| avg_hold_time_bars | 10.7969 |
| exposure | 0.2329 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
