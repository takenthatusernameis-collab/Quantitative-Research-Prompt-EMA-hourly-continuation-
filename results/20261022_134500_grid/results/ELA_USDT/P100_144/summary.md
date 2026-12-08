# EMA Hourly Continuation — ELA/USDT P100_144

**Symbol:** ELA/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 338 |
| net_profit_factor | 0.3913 |
| net_win_rate | 0.4142 |
| gross_profit_factor | 0.7919 |
| gross_win_rate | 0.4290 |
| sharpe_ratio | -6.9094 |
| sortino_ratio | -2.4183 |
| max_drawdown | 0.8127 |
| cagr | -0.7036 |
| net_avg_win | 37.2365 |
| net_avg_loss | -67.2843 |
| avg_hold_time_bars | 6.2367 |
| exposure | 0.1757 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
