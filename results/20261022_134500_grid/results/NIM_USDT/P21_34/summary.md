# EMA Hourly Continuation — NIM/USDT P21_34

**Symbol:** NIM/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 619 |
| net_profit_factor | 0.2833 |
| net_win_rate | 0.3118 |
| gross_profit_factor | 0.6684 |
| gross_win_rate | 0.3489 |
| sharpe_ratio | -14.7691 |
| sortino_ratio | -7.1836 |
| max_drawdown | 0.9948 |
| cagr | -0.9769 |
| net_avg_win | 20.3684 |
| net_avg_loss | -32.5732 |
| avg_hold_time_bars | 4.6575 |
| exposure | 0.2383 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
