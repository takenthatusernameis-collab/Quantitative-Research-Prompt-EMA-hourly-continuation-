# EMA Hourly Continuation — OVR/USDT P8_50

**Symbol:** OVR/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 399 |
| net_profit_factor | 0.3700 |
| net_win_rate | 0.4135 |
| gross_profit_factor | 0.6842 |
| gross_win_rate | 0.4361 |
| sharpe_ratio | -7.0816 |
| sortino_ratio | -2.6891 |
| max_drawdown | 0.8446 |
| cagr | -0.7376 |
| net_avg_win | 29.8987 |
| net_avg_loss | -56.9811 |
| avg_hold_time_bars | 15.5639 |
| exposure | 0.5175 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
