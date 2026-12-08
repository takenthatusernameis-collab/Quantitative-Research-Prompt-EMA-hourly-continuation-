# EMA Hourly Continuation — WOD/USDT P50_144

**Symbol:** WOD/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 273 |
| net_profit_factor | 0.4466 |
| net_win_rate | 0.4249 |
| gross_profit_factor | 0.7599 |
| gross_win_rate | 0.4322 |
| sharpe_ratio | -5.0415 |
| sortino_ratio | -1.5727 |
| max_drawdown | 0.6536 |
| cagr | -0.5388 |
| net_avg_win | 45.4768 |
| net_avg_loss | -75.2298 |
| avg_hold_time_bars | 13.0623 |
| exposure | 0.2972 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
