# EMA Hourly Continuation — COQ/USDT P12_89

**Symbol:** COQ/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 466 |
| net_profit_factor | 0.5097 |
| net_win_rate | 0.3863 |
| gross_profit_factor | 0.7076 |
| gross_win_rate | 0.3884 |
| sharpe_ratio | -7.1008 |
| sortino_ratio | -2.8941 |
| max_drawdown | 0.8595 |
| cagr | -0.7551 |
| net_avg_win | 49.3504 |
| net_avg_loss | -60.9335 |
| avg_hold_time_bars | 14.2296 |
| exposure | 0.5526 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
