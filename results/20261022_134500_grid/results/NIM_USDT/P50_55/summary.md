# EMA Hourly Continuation — NIM/USDT P50_55

**Symbol:** NIM/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 370 |
| net_profit_factor | 0.1345 |
| net_win_rate | 0.1892 |
| gross_profit_factor | 0.4182 |
| gross_win_rate | 0.2514 |
| sharpe_ratio | -15.1689 |
| sortino_ratio | -6.1501 |
| max_drawdown | 0.9904 |
| cagr | -0.9651 |
| net_avg_win | 21.9756 |
| net_avg_loss | -38.1376 |
| avg_hold_time_bars | 5.9676 |
| exposure | 0.1825 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
