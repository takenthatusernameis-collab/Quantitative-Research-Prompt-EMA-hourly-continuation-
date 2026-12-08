# EMA Hourly Continuation — WELL/USDT P100_144

**Symbol:** WELL/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 225 |
| net_profit_factor | 0.3869 |
| net_win_rate | 0.3867 |
| gross_profit_factor | 0.7225 |
| gross_win_rate | 0.4089 |
| sharpe_ratio | -5.9730 |
| sortino_ratio | -1.7317 |
| max_drawdown | 0.6889 |
| cagr | -0.5668 |
| net_avg_win | 49.4729 |
| net_avg_loss | -80.6134 |
| avg_hold_time_bars | 6.9200 |
| exposure | 0.1298 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
