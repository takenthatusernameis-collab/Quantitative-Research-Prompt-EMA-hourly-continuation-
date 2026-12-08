# EMA Hourly Continuation — COW/USDT P20_144

**Symbol:** COW/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 234 |
| net_profit_factor | 0.8293 |
| net_win_rate | 0.5214 |
| gross_profit_factor | 1.1350 |
| gross_win_rate | 0.5299 |
| sharpe_ratio | -1.1666 |
| sortino_ratio | -0.3433 |
| max_drawdown | 0.2831 |
| cagr | -0.1493 |
| net_avg_win | 79.6568 |
| net_avg_loss | -104.6348 |
| avg_hold_time_bars | 28.7906 |
| exposure | 0.5569 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
