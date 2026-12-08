# EMA Hourly Continuation — QTUM/USDT P20_34

**Symbol:** QTUM/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 471 |
| net_profit_factor | 0.3949 |
| net_win_rate | 0.4098 |
| gross_profit_factor | 0.9314 |
| gross_win_rate | 0.4586 |
| sharpe_ratio | -9.1834 |
| sortino_ratio | -3.8412 |
| max_drawdown | 0.9321 |
| cagr | -0.8565 |
| net_avg_win | 31.4441 |
| net_avg_loss | -55.2825 |
| avg_hold_time_bars | 5.8004 |
| exposure | 0.2277 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
