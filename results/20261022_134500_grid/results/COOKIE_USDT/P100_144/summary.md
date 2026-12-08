# EMA Hourly Continuation — COOKIE/USDT P100_144

**Symbol:** COOKIE/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 283 |
| net_profit_factor | 0.5039 |
| net_win_rate | 0.4488 |
| gross_profit_factor | 0.9393 |
| gross_win_rate | 0.4770 |
| sharpe_ratio | -4.9970 |
| sortino_ratio | -1.6005 |
| max_drawdown | 0.6675 |
| cagr | -0.5434 |
| net_avg_win | 52.6537 |
| net_avg_loss | -85.0615 |
| avg_hold_time_bars | 4.5760 |
| exposure | 0.1079 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
