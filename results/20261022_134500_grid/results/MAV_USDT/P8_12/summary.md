# EMA Hourly Continuation — MAV/USDT P8_12

**Symbol:** MAV/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 706 |
| net_profit_factor | 0.2966 |
| net_win_rate | 0.3598 |
| gross_profit_factor | 0.6671 |
| gross_win_rate | 0.4023 |
| sharpe_ratio | -13.1938 |
| sortino_ratio | -6.7650 |
| max_drawdown | 0.9908 |
| cagr | -0.9661 |
| net_avg_win | 16.4476 |
| net_avg_loss | -31.1600 |
| avg_hold_time_bars | 3.9674 |
| exposure | 0.2315 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
