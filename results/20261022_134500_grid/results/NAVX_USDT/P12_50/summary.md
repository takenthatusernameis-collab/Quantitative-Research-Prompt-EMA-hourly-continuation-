# EMA Hourly Continuation — NAVX/USDT P12_50

**Symbol:** NAVX/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 599 |
| net_profit_factor | 0.4305 |
| net_win_rate | 0.3856 |
| gross_profit_factor | 0.6670 |
| gross_win_rate | 0.3873 |
| sharpe_ratio | -9.1657 |
| sortino_ratio | -4.2629 |
| max_drawdown | 0.9459 |
| cagr | -0.8787 |
| net_avg_win | 30.9068 |
| net_avg_loss | -45.0628 |
| avg_hold_time_bars | 7.9683 |
| exposure | 0.3977 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
