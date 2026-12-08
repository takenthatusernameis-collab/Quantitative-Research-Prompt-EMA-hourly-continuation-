# EMA Hourly Continuation — MAV/USDT P8_26

**Symbol:** MAV/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 602 |
| net_profit_factor | 0.5222 |
| net_win_rate | 0.4302 |
| gross_profit_factor | 0.8726 |
| gross_win_rate | 0.4485 |
| sharpe_ratio | -7.5412 |
| sortino_ratio | -3.5170 |
| max_drawdown | 0.9050 |
| cagr | -0.8159 |
| net_avg_win | 38.1150 |
| net_avg_loss | -55.1175 |
| avg_hold_time_bars | 6.1329 |
| exposure | 0.3052 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
