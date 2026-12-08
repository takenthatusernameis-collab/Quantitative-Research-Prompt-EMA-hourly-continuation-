# EMA Hourly Continuation — MAVIA/USDT P100_144

**Symbol:** MAVIA/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 301 |
| net_profit_factor | 0.3973 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.7695 |
| gross_win_rate | 0.4385 |
| sharpe_ratio | -6.2648 |
| sortino_ratio | -2.0814 |
| max_drawdown | 0.7516 |
| cagr | -0.6382 |
| net_avg_win | 38.4000 |
| net_avg_loss | -72.4954 |
| avg_hold_time_bars | 3.6346 |
| exposure | 0.0912 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
