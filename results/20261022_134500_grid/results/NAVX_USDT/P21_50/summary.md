# EMA Hourly Continuation — NAVX/USDT P21_50

**Symbol:** NAVX/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 519 |
| net_profit_factor | 0.3666 |
| net_win_rate | 0.3738 |
| gross_profit_factor | 0.6274 |
| gross_win_rate | 0.3854 |
| sharpe_ratio | -9.4075 |
| sortino_ratio | -4.1221 |
| max_drawdown | 0.9385 |
| cagr | -0.8643 |
| net_avg_win | 27.9000 |
| net_avg_loss | -45.4276 |
| avg_hold_time_bars | 6.0482 |
| exposure | 0.2616 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
