# EMA Hourly Continuation — OVR/USDT P8_144

**Symbol:** OVR/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 211 |
| net_profit_factor | 0.4477 |
| net_win_rate | 0.4123 |
| gross_profit_factor | 0.7090 |
| gross_win_rate | 0.4265 |
| sharpe_ratio | -4.6778 |
| sortino_ratio | -1.2822 |
| max_drawdown | 0.5851 |
| cagr | -0.4722 |
| net_avg_win | 54.3414 |
| net_avg_loss | -85.1609 |
| avg_hold_time_bars | 41.6066 |
| exposure | 0.7316 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
