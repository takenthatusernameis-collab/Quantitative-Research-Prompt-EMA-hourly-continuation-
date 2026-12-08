# EMA Hourly Continuation — BANANA/USDT P26_89

**Symbol:** BANANA/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 382 |
| net_profit_factor | 0.6219 |
| net_win_rate | 0.4764 |
| gross_profit_factor | 1.0183 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -4.2428 |
| sortino_ratio | -1.5857 |
| max_drawdown | 0.6791 |
| cagr | -0.5276 |
| net_avg_win | 58.2852 |
| net_avg_loss | -85.2882 |
| avg_hold_time_bars | 11.4346 |
| exposure | 0.3611 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
