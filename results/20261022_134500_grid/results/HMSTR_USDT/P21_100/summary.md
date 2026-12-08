# EMA Hourly Continuation — HMSTR/USDT P21_100

**Symbol:** HMSTR/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 384 |
| net_profit_factor | 0.5722 |
| net_win_rate | 0.4792 |
| gross_profit_factor | 0.9548 |
| gross_win_rate | 0.4948 |
| sharpe_ratio | -4.4538 |
| sortino_ratio | -1.6626 |
| max_drawdown | 0.6974 |
| cagr | -0.5527 |
| net_avg_win | 48.5378 |
| net_avg_loss | -78.0431 |
| avg_hold_time_bars | 13.2318 |
| exposure | 0.4234 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
