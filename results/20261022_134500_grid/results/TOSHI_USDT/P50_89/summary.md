# EMA Hourly Continuation — TOSHI/USDT P50_89

**Symbol:** TOSHI/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 414 |
| net_profit_factor | 0.5031 |
| net_win_rate | 0.4300 |
| gross_profit_factor | 0.8896 |
| gross_win_rate | 0.4444 |
| sharpe_ratio | -7.2758 |
| sortino_ratio | -2.7807 |
| max_drawdown | 0.8612 |
| cagr | -0.7594 |
| net_avg_win | 48.9266 |
| net_avg_loss | -73.3525 |
| avg_hold_time_bars | 4.3478 |
| exposure | 0.1488 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
