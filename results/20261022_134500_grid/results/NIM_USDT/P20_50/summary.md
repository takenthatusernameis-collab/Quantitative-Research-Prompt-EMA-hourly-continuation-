# EMA Hourly Continuation — NIM/USDT P20_50

**Symbol:** NIM/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 474 |
| net_profit_factor | 0.3506 |
| net_win_rate | 0.3608 |
| gross_profit_factor | 0.6600 |
| gross_win_rate | 0.3924 |
| sharpe_ratio | -9.8297 |
| sortino_ratio | -4.0928 |
| max_drawdown | 0.9410 |
| cagr | -0.8708 |
| net_avg_win | 29.6970 |
| net_avg_loss | -47.8073 |
| avg_hold_time_bars | 8.9705 |
| exposure | 0.3514 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
