# EMA Hourly Continuation — NAVX/USDT P100_144

**Symbol:** NAVX/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 327 |
| net_profit_factor | 0.3605 |
| net_win_rate | 0.3792 |
| gross_profit_factor | 0.6865 |
| gross_win_rate | 0.4006 |
| sharpe_ratio | -7.6199 |
| sortino_ratio | -2.6441 |
| max_drawdown | 0.8408 |
| cagr | -0.7321 |
| net_avg_win | 37.9785 |
| net_avg_loss | -64.3512 |
| avg_hold_time_bars | 5.4495 |
| exposure | 0.1485 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
