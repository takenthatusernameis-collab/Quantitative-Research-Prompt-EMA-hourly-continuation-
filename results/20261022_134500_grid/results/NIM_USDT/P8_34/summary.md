# EMA Hourly Continuation — NIM/USDT P8_34

**Symbol:** NIM/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 668 |
| net_profit_factor | 0.3782 |
| net_win_rate | 0.3802 |
| gross_profit_factor | 0.7018 |
| gross_win_rate | 0.3937 |
| sharpe_ratio | -11.1054 |
| sortino_ratio | -5.4578 |
| max_drawdown | 0.9782 |
| cagr | -0.9354 |
| net_avg_win | 23.4053 |
| net_avg_loss | -37.9651 |
| avg_hold_time_bars | 8.4940 |
| exposure | 0.4690 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
