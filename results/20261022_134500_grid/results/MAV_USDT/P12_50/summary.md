# EMA Hourly Continuation — MAV/USDT P12_50

**Symbol:** MAV/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 440 |
| net_profit_factor | 0.5145 |
| net_win_rate | 0.4273 |
| gross_profit_factor | 0.8445 |
| gross_win_rate | 0.4477 |
| sharpe_ratio | -6.1978 |
| sortino_ratio | -2.4747 |
| max_drawdown | 0.8070 |
| cagr | -0.6905 |
| net_avg_win | 45.2156 |
| net_avg_loss | -65.5593 |
| avg_hold_time_bars | 10.6432 |
| exposure | 0.3871 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
