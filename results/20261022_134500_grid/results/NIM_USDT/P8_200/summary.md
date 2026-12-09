# EMA Hourly Continuation — NIM/USDT P8_200

**Symbol:** NIM/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 248 |
| net_profit_factor | 0.4885 |
| net_win_rate | 0.3750 |
| gross_profit_factor | 0.6606 |
| gross_win_rate | 0.3790 |
| sharpe_ratio | -5.1147 |
| sortino_ratio | -1.5218 |
| max_drawdown | 0.6504 |
| cagr | -0.5183 |
| net_avg_win | 65.2348 |
| net_avg_loss | -80.1292 |
| avg_hold_time_bars | 37.2056 |
| exposure | 0.7626 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
