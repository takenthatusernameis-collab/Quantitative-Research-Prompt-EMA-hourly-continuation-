# EMA Hourly Continuation — NIM/USDT P55_100

**Symbol:** NIM/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 256 |
| net_profit_factor | 0.2911 |
| net_win_rate | 0.3320 |
| gross_profit_factor | 0.5491 |
| gross_win_rate | 0.3477 |
| sharpe_ratio | -8.0039 |
| sortino_ratio | -2.4589 |
| max_drawdown | 0.8246 |
| cagr | -0.7116 |
| net_avg_win | 39.6343 |
| net_avg_loss | -67.6796 |
| avg_hold_time_bars | 9.7539 |
| exposure | 0.2064 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
