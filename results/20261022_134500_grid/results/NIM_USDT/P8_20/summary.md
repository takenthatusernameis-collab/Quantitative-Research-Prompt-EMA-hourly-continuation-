# EMA Hourly Continuation — NIM/USDT P8_20

**Symbol:** NIM/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 895 |
| net_profit_factor | 0.3152 |
| net_win_rate | 0.3084 |
| gross_profit_factor | 0.7293 |
| gross_win_rate | 0.3374 |
| sharpe_ratio | -18.0740 |
| sortino_ratio | -10.5662 |
| max_drawdown | 0.9996 |
| cagr | -0.9962 |
| net_avg_win | 16.6672 |
| net_avg_loss | -23.5792 |
| avg_hold_time_bars | 4.7385 |
| exposure | 0.3505 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
