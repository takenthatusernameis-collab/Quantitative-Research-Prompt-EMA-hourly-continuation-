# EMA Hourly Continuation — NIM/USDT P21_50

**Symbol:** NIM/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 476 |
| net_profit_factor | 0.3426 |
| net_win_rate | 0.3529 |
| gross_profit_factor | 0.6441 |
| gross_win_rate | 0.3866 |
| sharpe_ratio | -10.0990 |
| sortino_ratio | -4.2160 |
| max_drawdown | 0.9468 |
| cagr | -0.8792 |
| net_avg_win | 29.3518 |
| net_avg_loss | -46.7249 |
| avg_hold_time_bars | 8.7710 |
| exposure | 0.3451 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
