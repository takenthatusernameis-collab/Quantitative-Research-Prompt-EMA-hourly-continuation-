# EMA Hourly Continuation — NIM/USDT P12_21

**Symbol:** NIM/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 797 |
| net_profit_factor | 0.2308 |
| net_win_rate | 0.2610 |
| gross_profit_factor | 0.6069 |
| gross_win_rate | 0.2999 |
| sharpe_ratio | -19.0371 |
| sortino_ratio | -10.6863 |
| max_drawdown | 0.9996 |
| cagr | -0.9966 |
| net_avg_win | 14.4160 |
| net_avg_loss | -22.0622 |
| avg_hold_time_bars | 4.0928 |
| exposure | 0.2696 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
