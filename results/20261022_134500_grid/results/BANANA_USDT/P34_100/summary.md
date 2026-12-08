# EMA Hourly Continuation — BANANA/USDT P34_100

**Symbol:** BANANA/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 371 |
| net_profit_factor | 0.6025 |
| net_win_rate | 0.4609 |
| gross_profit_factor | 0.9685 |
| gross_win_rate | 0.4771 |
| sharpe_ratio | -4.7664 |
| sortino_ratio | -1.7482 |
| max_drawdown | 0.7026 |
| cagr | -0.5658 |
| net_avg_win | 60.6344 |
| net_avg_loss | -86.0437 |
| avg_hold_time_bars | 10.2668 |
| exposure | 0.3149 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
