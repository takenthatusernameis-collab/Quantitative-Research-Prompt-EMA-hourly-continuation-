# EMA Hourly Continuation — NAKA/USDT P50_100

**Symbol:** NAKA/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 302 |
| net_profit_factor | 0.5087 |
| net_win_rate | 0.4470 |
| gross_profit_factor | 0.9774 |
| gross_win_rate | 0.4801 |
| sharpe_ratio | -5.7624 |
| sortino_ratio | -1.8706 |
| max_drawdown | 0.7609 |
| cagr | -0.6227 |
| net_avg_win | 56.5297 |
| net_avg_loss | -89.8242 |
| avg_hold_time_bars | 6.9868 |
| exposure | 0.1758 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
