# EMA Hourly Continuation — NIM/USDT P20_200

**Symbol:** NIM/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 220 |
| net_profit_factor | 0.4748 |
| net_win_rate | 0.3909 |
| gross_profit_factor | 0.6662 |
| gross_win_rate | 0.3955 |
| sharpe_ratio | -4.5602 |
| sortino_ratio | -1.2674 |
| max_drawdown | 0.5785 |
| cagr | -0.4613 |
| net_avg_win | 60.3864 |
| net_avg_loss | -81.6225 |
| avg_hold_time_bars | 34.5227 |
| exposure | 0.6277 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
