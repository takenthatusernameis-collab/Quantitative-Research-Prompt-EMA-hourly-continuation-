# EMA Hourly Continuation — POND/USDT P8_144

**Symbol:** POND/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 345 |
| net_profit_factor | 0.3528 |
| net_win_rate | 0.3449 |
| gross_profit_factor | 0.5335 |
| gross_win_rate | 0.3565 |
| sharpe_ratio | -7.1869 |
| sortino_ratio | -2.5229 |
| max_drawdown | 0.8152 |
| cagr | -0.7035 |
| net_avg_win | 37.1398 |
| net_avg_loss | -55.4343 |
| avg_hold_time_bars | 24.7217 |
| exposure | 0.7107 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
