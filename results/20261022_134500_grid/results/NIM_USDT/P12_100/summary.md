# EMA Hourly Continuation — NIM/USDT P12_100

**Symbol:** NIM/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 293 |
| net_profit_factor | 0.4634 |
| net_win_rate | 0.4061 |
| gross_profit_factor | 0.6604 |
| gross_win_rate | 0.4061 |
| sharpe_ratio | -5.1382 |
| sortino_ratio | -1.6668 |
| max_drawdown | 0.6794 |
| cagr | -0.5490 |
| net_avg_win | 48.4070 |
| net_avg_loss | -71.4408 |
| avg_hold_time_bars | 26.6689 |
| exposure | 0.6458 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
