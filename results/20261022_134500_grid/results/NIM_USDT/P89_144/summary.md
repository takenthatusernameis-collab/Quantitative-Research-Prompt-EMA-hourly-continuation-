# EMA Hourly Continuation — NIM/USDT P89_144

**Symbol:** NIM/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 220 |
| net_profit_factor | 0.3074 |
| net_win_rate | 0.3318 |
| gross_profit_factor | 0.5369 |
| gross_win_rate | 0.3409 |
| sharpe_ratio | -6.9453 |
| sortino_ratio | -1.9661 |
| max_drawdown | 0.7519 |
| cagr | -0.6250 |
| net_avg_win | 45.1035 |
| net_avg_loss | -72.8707 |
| avg_hold_time_bars | 9.9227 |
| exposure | 0.1804 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
