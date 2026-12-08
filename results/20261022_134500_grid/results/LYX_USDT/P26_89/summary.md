# EMA Hourly Continuation — LYX/USDT P26_89

**Symbol:** LYX/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 494 |
| net_profit_factor | 0.4752 |
| net_win_rate | 0.3968 |
| gross_profit_factor | 0.6733 |
| gross_win_rate | 0.4028 |
| sharpe_ratio | -7.1153 |
| sortino_ratio | -2.9969 |
| max_drawdown | 0.8631 |
| cagr | -0.7649 |
| net_avg_win | 39.8420 |
| net_avg_loss | -55.1429 |
| avg_hold_time_bars | 8.4919 |
| exposure | 0.3496 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
