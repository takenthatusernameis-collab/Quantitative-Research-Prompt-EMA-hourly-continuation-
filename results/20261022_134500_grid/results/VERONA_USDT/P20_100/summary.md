# EMA Hourly Continuation — VERONA/USDT P20_100

**Symbol:** VERONA/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 321 |
| net_profit_factor | 0.3937 |
| net_win_rate | 0.3738 |
| gross_profit_factor | 0.6048 |
| gross_win_rate | 0.3801 |
| sharpe_ratio | -6.5626 |
| sortino_ratio | -2.2302 |
| max_drawdown | 0.7756 |
| cagr | -0.6594 |
| net_avg_win | 41.7307 |
| net_avg_loss | -63.2864 |
| avg_hold_time_bars | 13.7913 |
| exposure | 0.3689 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
