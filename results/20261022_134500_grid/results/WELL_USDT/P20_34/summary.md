# EMA Hourly Continuation — WELL/USDT P20_34

**Symbol:** WELL/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 501 |
| net_profit_factor | 0.3881 |
| net_win_rate | 0.4132 |
| gross_profit_factor | 0.8239 |
| gross_win_rate | 0.4411 |
| sharpe_ratio | -8.8477 |
| sortino_ratio | -3.7999 |
| max_drawdown | 0.9276 |
| cagr | -0.8506 |
| net_avg_win | 28.3739 |
| net_avg_loss | -51.4740 |
| avg_hold_time_bars | 5.0100 |
| exposure | 0.2092 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
