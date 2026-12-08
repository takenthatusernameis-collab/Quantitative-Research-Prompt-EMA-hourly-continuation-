# EMA Hourly Continuation — C98/USDT P55_100

**Symbol:** C98/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 349 |
| net_profit_factor | 0.5251 |
| net_win_rate | 0.4728 |
| gross_profit_factor | 0.9355 |
| gross_win_rate | 0.4900 |
| sharpe_ratio | -4.7135 |
| sortino_ratio | -1.6978 |
| max_drawdown | 0.6672 |
| cagr | -0.5467 |
| net_avg_win | 44.3428 |
| net_avg_loss | -75.7247 |
| avg_hold_time_bars | 6.5473 |
| exposure | 0.1904 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
