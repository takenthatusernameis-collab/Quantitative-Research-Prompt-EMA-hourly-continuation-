# EMA Hourly Continuation — MAV/USDT P21_50

**Symbol:** MAV/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 427 |
| net_profit_factor | 0.5531 |
| net_win_rate | 0.4660 |
| gross_profit_factor | 0.9391 |
| gross_win_rate | 0.4801 |
| sharpe_ratio | -5.3092 |
| sortino_ratio | -2.1054 |
| max_drawdown | 0.7562 |
| cagr | -0.6291 |
| net_avg_win | 46.3945 |
| net_avg_loss | -73.2059 |
| avg_hold_time_bars | 7.1616 |
| exposure | 0.2528 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
