# EMA Hourly Continuation — NIM/USDT P100_144

**Symbol:** NIM/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 220 |
| net_profit_factor | 0.3041 |
| net_win_rate | 0.3318 |
| gross_profit_factor | 0.5721 |
| gross_win_rate | 0.3409 |
| sharpe_ratio | -7.2245 |
| sortino_ratio | -2.0579 |
| max_drawdown | 0.7726 |
| cagr | -0.6456 |
| net_avg_win | 45.5614 |
| net_avg_loss | -74.4128 |
| avg_hold_time_bars | 8.2955 |
| exposure | 0.1508 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
