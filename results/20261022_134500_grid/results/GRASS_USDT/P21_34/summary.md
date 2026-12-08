# EMA Hourly Continuation — GRASS/USDT P21_34

**Symbol:** GRASS/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 658 |
| net_profit_factor | 0.4780 |
| net_win_rate | 0.4574 |
| gross_profit_factor | 0.9544 |
| gross_win_rate | 0.4742 |
| sharpe_ratio | -7.9646 |
| sortino_ratio | -3.9089 |
| max_drawdown | 0.9268 |
| cagr | -0.8501 |
| net_avg_win | 28.1645 |
| net_avg_loss | -49.6764 |
| avg_hold_time_bars | 2.9179 |
| exposure | 0.1600 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
