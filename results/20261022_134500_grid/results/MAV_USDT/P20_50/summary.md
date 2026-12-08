# EMA Hourly Continuation — MAV/USDT P20_50

**Symbol:** MAV/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 431 |
| net_profit_factor | 0.5387 |
| net_win_rate | 0.4617 |
| gross_profit_factor | 0.9198 |
| gross_win_rate | 0.4780 |
| sharpe_ratio | -5.4973 |
| sortino_ratio | -2.1819 |
| max_drawdown | 0.7726 |
| cagr | -0.6450 |
| net_avg_win | 44.6332 |
| net_avg_loss | -71.0739 |
| avg_hold_time_bars | 7.3527 |
| exposure | 0.2619 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
