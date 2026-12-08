# EMA Hourly Continuation — ACT/USDT P8_55

**Symbol:** ACT/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 422 |
| net_profit_factor | 0.6148 |
| net_win_rate | 0.4502 |
| gross_profit_factor | 0.8424 |
| gross_win_rate | 0.4550 |
| sharpe_ratio | -4.2732 |
| sortino_ratio | -1.6751 |
| max_drawdown | 0.6844 |
| cagr | -0.5457 |
| net_avg_win | 55.4956 |
| net_avg_loss | -73.9240 |
| avg_hold_time_bars | 14.9526 |
| exposure | 0.5258 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
