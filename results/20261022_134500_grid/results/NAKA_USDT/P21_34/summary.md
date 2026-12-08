# EMA Hourly Continuation — NAKA/USDT P21_34

**Symbol:** NAKA/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 537 |
| net_profit_factor | 0.3504 |
| net_win_rate | 0.3892 |
| gross_profit_factor | 0.7979 |
| gross_win_rate | 0.4227 |
| sharpe_ratio | -11.3388 |
| sortino_ratio | -4.9845 |
| max_drawdown | 0.9776 |
| cagr | -0.9375 |
| net_avg_win | 25.2327 |
| net_avg_loss | -45.8817 |
| avg_hold_time_bars | 3.4507 |
| exposure | 0.1544 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
