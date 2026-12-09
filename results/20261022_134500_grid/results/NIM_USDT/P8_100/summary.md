# EMA Hourly Continuation — NIM/USDT P8_100

**Symbol:** NIM/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 312 |
| net_profit_factor | 0.5016 |
| net_win_rate | 0.4103 |
| gross_profit_factor | 0.7153 |
| gross_win_rate | 0.4135 |
| sharpe_ratio | -5.1091 |
| sortino_ratio | -1.6996 |
| max_drawdown | 0.6877 |
| cagr | -0.5601 |
| net_avg_win | 53.3286 |
| net_avg_loss | -73.9603 |
| avg_hold_time_bars | 27.3333 |
| exposure | 0.7049 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
