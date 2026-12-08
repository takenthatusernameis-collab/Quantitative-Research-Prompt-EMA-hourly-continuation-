# EMA Hourly Continuation — XAVA/USDT P8_100

**Symbol:** XAVA/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 300 |
| net_profit_factor | 0.3660 |
| net_win_rate | 0.4100 |
| gross_profit_factor | 0.7497 |
| gross_win_rate | 0.4333 |
| sharpe_ratio | -6.8595 |
| sortino_ratio | -2.2417 |
| max_drawdown | 0.8395 |
| cagr | -0.6980 |
| net_avg_win | 37.8321 |
| net_avg_loss | -71.8286 |
| avg_hold_time_bars | 26.5300 |
| exposure | 0.6633 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
