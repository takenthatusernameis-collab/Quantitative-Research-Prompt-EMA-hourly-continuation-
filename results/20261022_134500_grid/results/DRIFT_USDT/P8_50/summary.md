# EMA Hourly Continuation — DRIFT/USDT P8_50

**Symbol:** DRIFT/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 523 |
| net_profit_factor | 0.6334 |
| net_win_rate | 0.4685 |
| gross_profit_factor | 0.9287 |
| gross_win_rate | 0.4857 |
| sharpe_ratio | -4.4135 |
| sortino_ratio | -1.9398 |
| max_drawdown | 0.7444 |
| cagr | -0.5977 |
| net_avg_win | 50.2637 |
| net_avg_loss | -69.9324 |
| avg_hold_time_bars | 11.5908 |
| exposure | 0.5052 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
