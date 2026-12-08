# EMA Hourly Continuation — BANANA/USDT P26_34

**Symbol:** BANANA/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 598 |
| net_profit_factor | 0.2859 |
| net_win_rate | 0.3679 |
| gross_profit_factor | 0.7675 |
| gross_win_rate | 0.4348 |
| sharpe_ratio | -12.4502 |
| sortino_ratio | -5.9113 |
| max_drawdown | 0.9847 |
| cagr | -0.9513 |
| net_avg_win | 17.9150 |
| net_avg_loss | -36.4744 |
| avg_hold_time_bars | 2.6171 |
| exposure | 0.1294 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
