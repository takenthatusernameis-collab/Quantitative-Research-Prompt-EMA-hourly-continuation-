# EMA Hourly Continuation — NAKA/USDT P50_55

**Symbol:** NAKA/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 374 |
| net_profit_factor | 0.1772 |
| net_win_rate | 0.2968 |
| gross_profit_factor | 0.6103 |
| gross_win_rate | 0.3636 |
| sharpe_ratio | -12.9508 |
| sortino_ratio | -5.0876 |
| max_drawdown | 0.9820 |
| cagr | -0.9463 |
| net_avg_win | 19.0441 |
| net_avg_loss | -45.3675 |
| avg_hold_time_bars | 2.2032 |
| exposure | 0.0687 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
