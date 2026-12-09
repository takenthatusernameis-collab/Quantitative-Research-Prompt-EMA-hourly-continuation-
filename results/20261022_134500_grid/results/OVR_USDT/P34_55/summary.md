# EMA Hourly Continuation — OVR/USDT P34_55

**Symbol:** OVR/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 297 |
| net_profit_factor | 0.3267 |
| net_win_rate | 0.4209 |
| gross_profit_factor | 0.8244 |
| gross_win_rate | 0.4714 |
| sharpe_ratio | -7.2209 |
| sortino_ratio | -2.4209 |
| max_drawdown | 0.8090 |
| cagr | -0.7014 |
| net_avg_win | 31.4073 |
| net_avg_loss | -69.8600 |
| avg_hold_time_bars | 5.0774 |
| exposure | 0.1257 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
