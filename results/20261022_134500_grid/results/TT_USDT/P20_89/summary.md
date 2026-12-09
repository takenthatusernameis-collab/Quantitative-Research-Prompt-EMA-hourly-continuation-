# EMA Hourly Continuation — TT/USDT P20_89

**Symbol:** TT/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1037 |
| net_profit_factor | 0.3953 |
| net_win_rate | 0.3086 |
| gross_profit_factor | 0.6640 |
| gross_win_rate | 0.3134 |
| sharpe_ratio | -11.9898 |
| sortino_ratio | -5.4517 |
| max_drawdown | 0.9988 |
| cagr | -0.9299 |
| net_avg_win | 20.3996 |
| net_avg_loss | -23.0343 |
| avg_hold_time_bars | 8.7473 |
| exposure | 0.4105 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
