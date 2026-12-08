# EMA Hourly Continuation — COW/USDT P8_20

**Symbol:** COW/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 765 |
| net_profit_factor | 0.3625 |
| net_win_rate | 0.4314 |
| gross_profit_factor | 0.7749 |
| gross_win_rate | 0.4667 |
| sharpe_ratio | -10.1521 |
| sortino_ratio | -5.4063 |
| max_drawdown | 0.9732 |
| cagr | -0.9255 |
| net_avg_win | 16.7548 |
| net_avg_loss | -35.0624 |
| avg_hold_time_bars | 4.5582 |
| exposure | 0.2883 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
