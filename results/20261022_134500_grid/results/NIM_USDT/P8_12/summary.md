# EMA Hourly Continuation — NIM/USDT P8_12

**Symbol:** NIM/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1052 |
| net_profit_factor | 0.2065 |
| net_win_rate | 0.2234 |
| gross_profit_factor | 0.6075 |
| gross_win_rate | 0.2880 |
| sharpe_ratio | -24.9330 |
| sortino_ratio | -16.5043 |
| max_drawdown | 1.0000 |
| cagr | -0.9999 |
| net_avg_win | 11.0738 |
| net_avg_loss | -15.4251 |
| avg_hold_time_bars | 2.9278 |
| exposure | 0.2546 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
