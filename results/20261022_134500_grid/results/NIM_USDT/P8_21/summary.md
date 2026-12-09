# EMA Hourly Continuation — NIM/USDT P8_21

**Symbol:** NIM/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 891 |
| net_profit_factor | 0.3080 |
| net_win_rate | 0.3120 |
| gross_profit_factor | 0.6998 |
| gross_win_rate | 0.3412 |
| sharpe_ratio | -17.7138 |
| sortino_ratio | -10.3288 |
| max_drawdown | 0.9995 |
| cagr | -0.9955 |
| net_avg_win | 16.0015 |
| net_avg_loss | -23.5606 |
| avg_hold_time_bars | 4.8092 |
| exposure | 0.3542 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
