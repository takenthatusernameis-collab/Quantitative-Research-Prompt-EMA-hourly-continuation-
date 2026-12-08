# EMA Hourly Continuation — HSK/USDT P20_50

**Symbol:** HSK/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 459 |
| net_profit_factor | 0.3369 |
| net_win_rate | 0.3638 |
| gross_profit_factor | 0.7260 |
| gross_win_rate | 0.4096 |
| sharpe_ratio | -10.8846 |
| sortino_ratio | -4.4793 |
| max_drawdown | 0.9646 |
| cagr | -0.9067 |
| net_avg_win | 29.2718 |
| net_avg_loss | -49.6924 |
| avg_hold_time_bars | 7.4989 |
| exposure | 0.2845 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
