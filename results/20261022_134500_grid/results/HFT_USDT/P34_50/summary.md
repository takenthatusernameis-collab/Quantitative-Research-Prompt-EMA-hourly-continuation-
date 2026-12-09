# EMA Hourly Continuation — HFT/USDT P34_50

**Symbol:** HFT/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 571 |
| net_profit_factor | 0.3372 |
| net_win_rate | 0.3835 |
| gross_profit_factor | 0.7284 |
| gross_win_rate | 0.3940 |
| sharpe_ratio | -10.6264 |
| sortino_ratio | -4.8461 |
| max_drawdown | 0.9660 |
| cagr | -0.9114 |
| net_avg_win | 22.4157 |
| net_avg_loss | -41.3556 |
| avg_hold_time_bars | 2.8371 |
| exposure | 0.1339 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
