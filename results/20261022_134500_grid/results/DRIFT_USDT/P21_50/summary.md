# EMA Hourly Continuation — DRIFT/USDT P21_50

**Symbol:** DRIFT/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 480 |
| net_profit_factor | 0.5942 |
| net_win_rate | 0.4729 |
| gross_profit_factor | 0.9651 |
| gross_win_rate | 0.4833 |
| sharpe_ratio | -5.3295 |
| sortino_ratio | -2.2301 |
| max_drawdown | 0.7933 |
| cagr | -0.6611 |
| net_avg_win | 49.8558 |
| net_avg_loss | -75.2811 |
| avg_hold_time_bars | 5.2208 |
| exposure | 0.2088 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
