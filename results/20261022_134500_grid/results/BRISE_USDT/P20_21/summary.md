# EMA Hourly Continuation — BRISE/USDT P20_21

**Symbol:** BRISE/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 480 |
| net_profit_factor | 0.1010 |
| net_win_rate | 0.1729 |
| gross_profit_factor | 0.2298 |
| gross_win_rate | 0.1750 |
| sharpe_ratio | -16.4736 |
| sortino_ratio | -7.3021 |
| max_drawdown | 0.9918 |
| cagr | -0.9699 |
| net_avg_win | 13.4200 |
| net_avg_loss | -27.7869 |
| avg_hold_time_bars | 1.7292 |
| exposure | 0.0692 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
