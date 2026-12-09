# EMA Hourly Continuation — NIM/USDT P34_200

**Symbol:** NIM/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 182 |
| net_profit_factor | 0.4064 |
| net_win_rate | 0.3516 |
| gross_profit_factor | 0.5322 |
| gross_win_rate | 0.3516 |
| sharpe_ratio | -4.8562 |
| sortino_ratio | -1.2384 |
| max_drawdown | 0.5612 |
| cagr | -0.4422 |
| net_avg_win | 59.1957 |
| net_avg_loss | -79.0102 |
| avg_hold_time_bars | 35.7088 |
| exposure | 0.5372 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
