# EMA Hourly Continuation — COOKIE/USDT P20_144

**Symbol:** COOKIE/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 285 |
| net_profit_factor | 0.5946 |
| net_win_rate | 0.4386 |
| gross_profit_factor | 0.8397 |
| gross_win_rate | 0.4491 |
| sharpe_ratio | -3.8968 |
| sortino_ratio | -1.2477 |
| max_drawdown | 0.5699 |
| cagr | -0.4488 |
| net_avg_win | 65.4318 |
| net_avg_loss | -85.9772 |
| avg_hold_time_bars | 22.6912 |
| exposure | 0.5389 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
