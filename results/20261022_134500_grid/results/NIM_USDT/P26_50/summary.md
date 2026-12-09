# EMA Hourly Continuation — NIM/USDT P26_50

**Symbol:** NIM/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 492 |
| net_profit_factor | 0.2979 |
| net_win_rate | 0.3089 |
| gross_profit_factor | 0.5829 |
| gross_win_rate | 0.3435 |
| sharpe_ratio | -12.5308 |
| sortino_ratio | -5.4111 |
| max_drawdown | 0.9788 |
| cagr | -0.9386 |
| net_avg_win | 27.3176 |
| net_avg_loss | -41.0011 |
| avg_hold_time_bars | 6.4045 |
| exposure | 0.2604 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
