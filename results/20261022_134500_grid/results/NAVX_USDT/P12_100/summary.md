# EMA Hourly Continuation — NAVX/USDT P12_100

**Symbol:** NAVX/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 341 |
| net_profit_factor | 0.5280 |
| net_win_rate | 0.4340 |
| gross_profit_factor | 0.7886 |
| gross_win_rate | 0.4399 |
| sharpe_ratio | -4.8763 |
| sortino_ratio | -1.6939 |
| max_drawdown | 0.6810 |
| cagr | -0.5628 |
| net_avg_win | 51.2462 |
| net_avg_loss | -74.4291 |
| avg_hold_time_bars | 22.3372 |
| exposure | 0.6348 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
