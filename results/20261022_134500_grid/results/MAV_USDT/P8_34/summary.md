# EMA Hourly Continuation — MAV/USDT P8_34

**Symbol:** MAV/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 575 |
| net_profit_factor | 0.5472 |
| net_win_rate | 0.4348 |
| gross_profit_factor | 0.8988 |
| gross_win_rate | 0.4574 |
| sharpe_ratio | -6.8367 |
| sortino_ratio | -3.1187 |
| max_drawdown | 0.8737 |
| cagr | -0.7737 |
| net_avg_win | 42.1256 |
| net_avg_loss | -59.2211 |
| avg_hold_time_bars | 7.1096 |
| exposure | 0.3379 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
