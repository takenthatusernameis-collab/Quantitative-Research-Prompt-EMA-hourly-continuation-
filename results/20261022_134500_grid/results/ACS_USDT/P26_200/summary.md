# EMA Hourly Continuation — ACS/USDT P26_200

**Symbol:** ACS/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 364 |
| net_profit_factor | 0.3215 |
| net_win_rate | 0.3297 |
| gross_profit_factor | 0.4774 |
| gross_win_rate | 0.3324 |
| sharpe_ratio | -8.5099 |
| sortino_ratio | -3.0594 |
| max_drawdown | 0.8767 |
| cagr | -0.7803 |
| net_avg_win | 34.6105 |
| net_avg_loss | -52.9519 |
| avg_hold_time_bars | 17.9203 |
| exposure | 0.5391 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
