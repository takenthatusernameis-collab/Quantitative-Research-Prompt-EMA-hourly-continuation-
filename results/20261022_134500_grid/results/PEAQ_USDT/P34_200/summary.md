# EMA Hourly Continuation — PEAQ/USDT P34_200

**Symbol:** PEAQ/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 215 |
| net_profit_factor | 0.7518 |
| net_win_rate | 0.4977 |
| gross_profit_factor | 0.9830 |
| gross_win_rate | 0.4977 |
| sharpe_ratio | -1.7463 |
| sortino_ratio | -0.4915 |
| max_drawdown | 0.3231 |
| cagr | -0.2074 |
| net_avg_win | 77.1835 |
| net_avg_loss | -101.7202 |
| avg_hold_time_bars | 26.3209 |
| exposure | 0.4716 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
