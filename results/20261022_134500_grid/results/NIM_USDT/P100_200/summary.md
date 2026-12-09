# EMA Hourly Continuation — NIM/USDT P100_200

**Symbol:** NIM/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 178 |
| net_profit_factor | 0.2995 |
| net_win_rate | 0.3034 |
| gross_profit_factor | 0.4661 |
| gross_win_rate | 0.3034 |
| sharpe_ratio | -6.5491 |
| sortino_ratio | -1.6700 |
| max_drawdown | 0.6925 |
| cagr | -0.5627 |
| net_avg_win | 53.9167 |
| net_avg_loss | -78.3945 |
| avg_hold_time_bars | 14.3989 |
| exposure | 0.2118 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
