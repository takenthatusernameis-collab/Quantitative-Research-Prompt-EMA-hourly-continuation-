# EMA Hourly Continuation — HSK/USDT P55_100

**Symbol:** HSK/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 294 |
| net_profit_factor | 0.2842 |
| net_win_rate | 0.3605 |
| gross_profit_factor | 0.7148 |
| gross_win_rate | 0.4184 |
| sharpe_ratio | -8.7212 |
| sortino_ratio | -2.9065 |
| max_drawdown | 0.8764 |
| cagr | -0.7757 |
| net_avg_win | 32.6957 |
| net_avg_loss | -64.8753 |
| avg_hold_time_bars | 6.7245 |
| exposure | 0.1634 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
