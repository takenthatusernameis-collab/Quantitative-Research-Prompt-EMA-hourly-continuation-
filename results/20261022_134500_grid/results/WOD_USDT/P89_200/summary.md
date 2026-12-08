# EMA Hourly Continuation — WOD/USDT P89_200

**Symbol:** WOD/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 215 |
| net_profit_factor | 0.5468 |
| net_win_rate | 0.4372 |
| gross_profit_factor | 0.8172 |
| gross_win_rate | 0.4465 |
| sharpe_ratio | -3.4882 |
| sortino_ratio | -0.9697 |
| max_drawdown | 0.4687 |
| cagr | -0.3660 |
| net_avg_win | 59.5962 |
| net_avg_loss | -84.6711 |
| avg_hold_time_bars | 14.2651 |
| exposure | 0.2556 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
