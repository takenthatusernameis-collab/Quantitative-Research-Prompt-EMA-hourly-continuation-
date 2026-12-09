# EMA Hourly Continuation — BRISE/USDT P26_100

**Symbol:** BRISE/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 524 |
| net_profit_factor | 0.3644 |
| net_win_rate | 0.3282 |
| gross_profit_factor | 0.5483 |
| gross_win_rate | 0.3282 |
| sharpe_ratio | -10.2311 |
| sortino_ratio | -4.5134 |
| max_drawdown | 0.9493 |
| cagr | -0.8808 |
| net_avg_win | 31.5270 |
| net_avg_loss | -42.2726 |
| avg_hold_time_bars | 7.6851 |
| exposure | 0.3356 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
