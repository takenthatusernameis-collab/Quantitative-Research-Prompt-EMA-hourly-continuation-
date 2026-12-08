# EMA Hourly Continuation — MAVIA/USDT P21_100

**Symbol:** MAVIA/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 418 |
| net_profit_factor | 0.5414 |
| net_win_rate | 0.4474 |
| gross_profit_factor | 0.8204 |
| gross_win_rate | 0.4498 |
| sharpe_ratio | -5.4607 |
| sortino_ratio | -2.1256 |
| max_drawdown | 0.7748 |
| cagr | -0.6449 |
| net_avg_win | 47.8357 |
| net_avg_loss | -71.5305 |
| avg_hold_time_bars | 12.9163 |
| exposure | 0.4499 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
