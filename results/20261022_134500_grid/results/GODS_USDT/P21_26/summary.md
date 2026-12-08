# EMA Hourly Continuation — GODS/USDT P21_26

**Symbol:** GODS/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 501 |
| net_profit_factor | 0.1724 |
| net_win_rate | 0.3573 |
| gross_profit_factor | 0.6515 |
| gross_win_rate | 0.4671 |
| sharpe_ratio | -12.6075 |
| sortino_ratio | -5.5835 |
| max_drawdown | 0.9838 |
| cagr | -0.9506 |
| net_avg_win | 11.4459 |
| net_avg_loss | -36.9146 |
| avg_hold_time_bars | 3.0938 |
| exposure | 0.1292 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
