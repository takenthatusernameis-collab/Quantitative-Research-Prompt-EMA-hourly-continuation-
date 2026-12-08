# EMA Hourly Continuation — LRC/USDT P12_100

**Symbol:** LRC/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 504 |
| net_profit_factor | 0.4429 |
| net_win_rate | 0.4028 |
| gross_profit_factor | 0.7001 |
| gross_win_rate | 0.4087 |
| sharpe_ratio | -7.6268 |
| sortino_ratio | -3.2375 |
| max_drawdown | 0.8881 |
| cagr | -0.7953 |
| net_avg_win | 34.7062 |
| net_avg_loss | -52.8472 |
| avg_hold_time_bars | 12.9563 |
| exposure | 0.5442 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
