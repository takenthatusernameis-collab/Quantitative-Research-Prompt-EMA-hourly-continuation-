# EMA Hourly Continuation — POLS/USDT P50_55

**Symbol:** POLS/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 562 |
| net_profit_factor | 0.1902 |
| net_win_rate | 0.2562 |
| gross_profit_factor | 0.5637 |
| gross_win_rate | 0.3025 |
| sharpe_ratio | -16.0539 |
| sortino_ratio | -7.5781 |
| max_drawdown | 0.9963 |
| cagr | -0.9831 |
| net_avg_win | 16.2522 |
| net_avg_loss | -29.4328 |
| avg_hold_time_bars | 2.9075 |
| exposure | 0.1362 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
