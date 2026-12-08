# EMA Hourly Continuation — LUMIA/USDT P21_55

**Symbol:** LUMIA/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 454 |
| net_profit_factor | 0.5501 |
| net_win_rate | 0.4692 |
| gross_profit_factor | 0.8898 |
| gross_win_rate | 0.4802 |
| sharpe_ratio | -4.8507 |
| sortino_ratio | -1.9668 |
| max_drawdown | 0.7494 |
| cagr | -0.6083 |
| net_avg_win | 41.6726 |
| net_avg_loss | -66.9512 |
| avg_hold_time_bars | 10.6454 |
| exposure | 0.3995 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
