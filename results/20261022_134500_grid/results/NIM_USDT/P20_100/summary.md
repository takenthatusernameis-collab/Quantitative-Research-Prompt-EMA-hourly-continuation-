# EMA Hourly Continuation — NIM/USDT P20_100

**Symbol:** NIM/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 335 |
| net_profit_factor | 0.4471 |
| net_win_rate | 0.4119 |
| gross_profit_factor | 0.6977 |
| gross_win_rate | 0.4149 |
| sharpe_ratio | -6.1239 |
| sortino_ratio | -2.1302 |
| max_drawdown | 0.7692 |
| cagr | -0.6451 |
| net_avg_win | 44.5768 |
| net_avg_loss | -69.8458 |
| avg_hold_time_bars | 17.3791 |
| exposure | 0.4812 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
