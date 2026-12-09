# EMA Hourly Continuation — OVR/USDT P26_50

**Symbol:** OVR/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 332 |
| net_profit_factor | 0.2879 |
| net_win_rate | 0.3946 |
| gross_profit_factor | 0.6788 |
| gross_win_rate | 0.4428 |
| sharpe_ratio | -8.1084 |
| sortino_ratio | -2.8790 |
| max_drawdown | 0.8593 |
| cagr | -0.7611 |
| net_avg_win | 26.5240 |
| net_avg_loss | -60.0393 |
| avg_hold_time_bars | 5.5090 |
| exposure | 0.1524 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
