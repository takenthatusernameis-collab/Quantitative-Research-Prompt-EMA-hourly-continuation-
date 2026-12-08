# EMA Hourly Continuation — ADX/USDT P12_21

**Symbol:** ADX/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 587 |
| net_profit_factor | 0.2356 |
| net_win_rate | 0.3509 |
| gross_profit_factor | 0.7983 |
| gross_win_rate | 0.4344 |
| sharpe_ratio | -13.9687 |
| sortino_ratio | -6.7235 |
| max_drawdown | 0.9925 |
| cagr | -0.9713 |
| net_avg_win | 14.8479 |
| net_avg_loss | -34.0716 |
| avg_hold_time_bars | 3.1772 |
| exposure | 0.1554 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
