# EMA Hourly Continuation — NAVX/USDT P26_100

**Symbol:** NAVX/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 322 |
| net_profit_factor | 0.4407 |
| net_win_rate | 0.4037 |
| gross_profit_factor | 0.6515 |
| gross_win_rate | 0.4099 |
| sharpe_ratio | -5.5368 |
| sortino_ratio | -1.9012 |
| max_drawdown | 0.7184 |
| cagr | -0.5877 |
| net_avg_win | 42.6101 |
| net_avg_loss | -65.4596 |
| avg_hold_time_bars | 14.7919 |
| exposure | 0.3969 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
