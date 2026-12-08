# EMA Hourly Continuation — NATIX/USDT P144_200

**Symbol:** NATIX/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 206 |
| net_profit_factor | 0.3940 |
| net_win_rate | 0.3786 |
| gross_profit_factor | 0.6542 |
| gross_win_rate | 0.3835 |
| sharpe_ratio | -5.4405 |
| sortino_ratio | -1.4796 |
| max_drawdown | 0.6439 |
| cagr | -0.5192 |
| net_avg_win | 52.7860 |
| net_avg_loss | -81.6367 |
| avg_hold_time_bars | 5.7524 |
| exposure | 0.0988 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
