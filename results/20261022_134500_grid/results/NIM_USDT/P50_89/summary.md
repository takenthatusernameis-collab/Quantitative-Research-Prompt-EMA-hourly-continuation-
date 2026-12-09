# EMA Hourly Continuation — NIM/USDT P50_89

**Symbol:** NIM/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 268 |
| net_profit_factor | 0.3010 |
| net_win_rate | 0.3358 |
| gross_profit_factor | 0.5728 |
| gross_win_rate | 0.3507 |
| sharpe_ratio | -8.2349 |
| sortino_ratio | -2.6009 |
| max_drawdown | 0.8390 |
| cagr | -0.7292 |
| net_avg_win | 39.9758 |
| net_avg_loss | -67.1450 |
| avg_hold_time_bars | 11.5187 |
| exposure | 0.2551 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
