# EMA Hourly Continuation — NIM/USDT P21_55

**Symbol:** NIM/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 453 |
| net_profit_factor | 0.3461 |
| net_win_rate | 0.3642 |
| gross_profit_factor | 0.6481 |
| gross_win_rate | 0.3885 |
| sharpe_ratio | -9.6094 |
| sortino_ratio | -3.8987 |
| max_drawdown | 0.9357 |
| cagr | -0.8603 |
| net_avg_win | 29.9619 |
| net_avg_loss | -49.5972 |
| avg_hold_time_bars | 9.7064 |
| exposure | 0.3634 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
