# EMA Hourly Continuation — NAKA/USDT P100_200

**Symbol:** NAKA/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 170 |
| net_profit_factor | 0.6101 |
| net_win_rate | 0.4824 |
| gross_profit_factor | 0.9816 |
| gross_win_rate | 0.4882 |
| sharpe_ratio | -2.8179 |
| sortino_ratio | -0.7039 |
| max_drawdown | 0.3917 |
| cagr | -0.2801 |
| net_avg_win | 69.1613 |
| net_avg_loss | -105.6399 |
| avg_hold_time_bars | 13.8765 |
| exposure | 0.1966 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
