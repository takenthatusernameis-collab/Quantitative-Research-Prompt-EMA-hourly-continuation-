# EMA Hourly Continuation — WILD/USDT P21_34

**Symbol:** WILD/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 561 |
| net_profit_factor | 0.4722 |
| net_win_rate | 0.4064 |
| gross_profit_factor | 0.9114 |
| gross_win_rate | 0.4242 |
| sharpe_ratio | -8.9336 |
| sortino_ratio | -4.0222 |
| max_drawdown | 0.9397 |
| cagr | -0.8648 |
| net_avg_win | 36.7017 |
| net_avg_loss | -53.2219 |
| avg_hold_time_bars | 3.7451 |
| exposure | 0.1751 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
