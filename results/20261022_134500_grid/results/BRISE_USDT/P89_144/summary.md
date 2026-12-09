# EMA Hourly Continuation — BRISE/USDT P89_144

**Symbol:** BRISE/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 309 |
| net_profit_factor | 0.2413 |
| net_win_rate | 0.2654 |
| gross_profit_factor | 0.3875 |
| gross_win_rate | 0.2654 |
| sharpe_ratio | -9.9952 |
| sortino_ratio | -3.4410 |
| max_drawdown | 0.8939 |
| cagr | -0.8056 |
| net_avg_win | 34.6771 |
| net_avg_loss | -51.9045 |
| avg_hold_time_bars | 4.1974 |
| exposure | 0.1081 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
