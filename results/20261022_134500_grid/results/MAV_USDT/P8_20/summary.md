# EMA Hourly Continuation — MAV/USDT P8_20

**Symbol:** MAV/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 624 |
| net_profit_factor | 0.4620 |
| net_win_rate | 0.4263 |
| gross_profit_factor | 0.8266 |
| gross_win_rate | 0.4455 |
| sharpe_ratio | -8.4304 |
| sortino_ratio | -4.0078 |
| max_drawdown | 0.9327 |
| cagr | -0.8563 |
| net_avg_win | 30.0707 |
| net_avg_loss | -48.3588 |
| avg_hold_time_bars | 5.1266 |
| exposure | 0.2644 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
