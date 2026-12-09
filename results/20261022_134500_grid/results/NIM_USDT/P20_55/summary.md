# EMA Hourly Continuation — NIM/USDT P20_55

**Symbol:** NIM/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 446 |
| net_profit_factor | 0.3547 |
| net_win_rate | 0.3722 |
| gross_profit_factor | 0.6498 |
| gross_win_rate | 0.3946 |
| sharpe_ratio | -9.2884 |
| sortino_ratio | -3.7458 |
| max_drawdown | 0.9285 |
| cagr | -0.8486 |
| net_avg_win | 30.6689 |
| net_avg_loss | -51.2632 |
| avg_hold_time_bars | 10.1233 |
| exposure | 0.3732 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
