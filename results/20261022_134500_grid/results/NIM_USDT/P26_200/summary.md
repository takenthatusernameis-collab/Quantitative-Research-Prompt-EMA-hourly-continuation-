# EMA Hourly Continuation — NIM/USDT P26_200

**Symbol:** NIM/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 208 |
| net_profit_factor | 0.4612 |
| net_win_rate | 0.3750 |
| gross_profit_factor | 0.6240 |
| gross_win_rate | 0.3750 |
| sharpe_ratio | -4.6895 |
| sortino_ratio | -1.2737 |
| max_drawdown | 0.5772 |
| cagr | -0.4546 |
| net_avg_win | 62.2429 |
| net_avg_loss | -80.9724 |
| avg_hold_time_bars | 34.1779 |
| exposure | 0.5876 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
