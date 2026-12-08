# EMA Hourly Continuation — NATIX/USDT P8_50

**Symbol:** NATIX/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 632 |
| net_profit_factor | 0.3578 |
| net_win_rate | 0.3750 |
| gross_profit_factor | 0.6324 |
| gross_win_rate | 0.3797 |
| sharpe_ratio | -9.7419 |
| sortino_ratio | -4.6364 |
| max_drawdown | 0.9589 |
| cagr | -0.9003 |
| net_avg_win | 22.5055 |
| net_avg_loss | -37.7432 |
| avg_hold_time_bars | 8.2453 |
| exposure | 0.4343 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
