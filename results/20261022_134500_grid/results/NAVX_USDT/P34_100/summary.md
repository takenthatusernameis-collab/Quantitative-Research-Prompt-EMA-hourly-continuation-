# EMA Hourly Continuation — NAVX/USDT P34_100

**Symbol:** NAVX/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 375 |
| net_profit_factor | 0.4079 |
| net_win_rate | 0.3787 |
| gross_profit_factor | 0.6424 |
| gross_win_rate | 0.3893 |
| sharpe_ratio | -7.2701 |
| sortino_ratio | -2.6936 |
| max_drawdown | 0.8368 |
| cagr | -0.7248 |
| net_avg_win | 40.2300 |
| net_avg_loss | -60.1054 |
| avg_hold_time_bars | 9.9467 |
| exposure | 0.3108 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
