# EMA Hourly Continuation — NIM/USDT P21_200

**Symbol:** NIM/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 217 |
| net_profit_factor | 0.4529 |
| net_win_rate | 0.3871 |
| gross_profit_factor | 0.6491 |
| gross_win_rate | 0.3917 |
| sharpe_ratio | -4.7294 |
| sortino_ratio | -1.3063 |
| max_drawdown | 0.5892 |
| cagr | -0.4712 |
| net_avg_win | 57.6737 |
| net_avg_loss | -80.4269 |
| avg_hold_time_bars | 35.1613 |
| exposure | 0.6306 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
