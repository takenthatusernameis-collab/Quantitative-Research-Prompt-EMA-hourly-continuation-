# EMA Hourly Continuation — LYX/USDT P20_100

**Symbol:** LYX/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 456 |
| net_profit_factor | 0.5681 |
| net_win_rate | 0.4232 |
| gross_profit_factor | 0.7840 |
| gross_win_rate | 0.4298 |
| sharpe_ratio | -5.5964 |
| sortino_ratio | -2.2639 |
| max_drawdown | 0.7986 |
| cagr | -0.6593 |
| net_avg_win | 52.5611 |
| net_avg_loss | -67.8941 |
| avg_hold_time_bars | 11.8202 |
| exposure | 0.4492 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
