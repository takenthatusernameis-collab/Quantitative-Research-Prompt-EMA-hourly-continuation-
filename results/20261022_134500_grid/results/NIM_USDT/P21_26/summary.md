# EMA Hourly Continuation — NIM/USDT P21_26

**Symbol:** NIM/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 682 |
| net_profit_factor | 0.2040 |
| net_win_rate | 0.2361 |
| gross_profit_factor | 0.6380 |
| gross_win_rate | 0.2962 |
| sharpe_ratio | -19.2470 |
| sortino_ratio | -10.2493 |
| max_drawdown | 0.9996 |
| cagr | -0.9962 |
| net_avg_win | 15.9111 |
| net_avg_loss | -24.1021 |
| avg_hold_time_bars | 3.3695 |
| exposure | 0.1899 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
