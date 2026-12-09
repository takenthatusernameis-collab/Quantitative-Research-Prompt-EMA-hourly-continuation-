# EMA Hourly Continuation — NIM/USDT P55_200

**Symbol:** NIM/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 162 |
| net_profit_factor | 0.3914 |
| net_win_rate | 0.3519 |
| gross_profit_factor | 0.5657 |
| gross_win_rate | 0.3704 |
| sharpe_ratio | -4.6817 |
| sortino_ratio | -1.1293 |
| max_drawdown | 0.5302 |
| cagr | -0.4140 |
| net_avg_win | 58.8893 |
| net_avg_loss | -81.6801 |
| avg_hold_time_bars | 27.1728 |
| exposure | 0.3638 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
