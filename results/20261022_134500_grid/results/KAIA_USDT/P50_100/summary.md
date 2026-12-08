# EMA Hourly Continuation — KAIA/USDT P50_100

**Symbol:** KAIA/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 352 |
| net_profit_factor | 0.3797 |
| net_win_rate | 0.4205 |
| gross_profit_factor | 0.8943 |
| gross_win_rate | 0.4517 |
| sharpe_ratio | -7.5215 |
| sortino_ratio | -2.6813 |
| max_drawdown | 0.8522 |
| cagr | -0.7477 |
| net_avg_win | 35.1847 |
| net_avg_loss | -67.2261 |
| avg_hold_time_bars | 6.3807 |
| exposure | 0.1856 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
