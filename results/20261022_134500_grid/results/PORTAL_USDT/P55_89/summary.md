# EMA Hourly Continuation — PORTAL/USDT P55_89

**Symbol:** PORTAL/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 439 |
| net_profit_factor | 0.4731 |
| net_win_rate | 0.4396 |
| gross_profit_factor | 0.8332 |
| gross_win_rate | 0.4579 |
| sharpe_ratio | -6.6079 |
| sortino_ratio | -2.6571 |
| max_drawdown | 0.8343 |
| cagr | -0.7237 |
| net_avg_win | 38.5322 |
| net_avg_loss | -63.9001 |
| avg_hold_time_bars | 3.8610 |
| exposure | 0.1412 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
