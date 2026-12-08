# EMA Hourly Continuation — BANANA/USDT P100_200

**Symbol:** BANANA/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 206 |
| net_profit_factor | 0.5717 |
| net_win_rate | 0.4660 |
| gross_profit_factor | 0.8658 |
| gross_win_rate | 0.4709 |
| sharpe_ratio | -3.2127 |
| sortino_ratio | -0.8819 |
| max_drawdown | 0.4777 |
| cagr | -0.3403 |
| net_avg_win | 60.7661 |
| net_avg_loss | -92.7582 |
| avg_hold_time_bars | 12.4320 |
| exposure | 0.2117 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
