# EMA Hourly Continuation — DRIFT/USDT P21_34

**Symbol:** DRIFT/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 562 |
| net_profit_factor | 0.4699 |
| net_win_rate | 0.4395 |
| gross_profit_factor | 0.8976 |
| gross_win_rate | 0.4609 |
| sharpe_ratio | -8.0315 |
| sortino_ratio | -3.6691 |
| max_drawdown | 0.9217 |
| cagr | -0.8304 |
| net_avg_win | 32.7315 |
| net_avg_loss | -54.6184 |
| avg_hold_time_bars | 3.1904 |
| exposure | 0.1494 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
