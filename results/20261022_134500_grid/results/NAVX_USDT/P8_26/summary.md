# EMA Hourly Continuation — NAVX/USDT P8_26

**Symbol:** NAVX/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 808 |
| net_profit_factor | 0.3708 |
| net_win_rate | 0.3552 |
| gross_profit_factor | 0.6528 |
| gross_win_rate | 0.3725 |
| sharpe_ratio | -12.9256 |
| sortino_ratio | -7.0180 |
| max_drawdown | 0.9917 |
| cagr | -0.9697 |
| net_avg_win | 20.3613 |
| net_avg_loss | -30.2502 |
| avg_hold_time_bars | 5.0161 |
| exposure | 0.3377 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
