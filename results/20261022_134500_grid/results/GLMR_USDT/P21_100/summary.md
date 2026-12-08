# EMA Hourly Continuation — GLMR/USDT P21_100

**Symbol:** GLMR/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 457 |
| net_profit_factor | 0.5210 |
| net_win_rate | 0.4311 |
| gross_profit_factor | 0.7994 |
| gross_win_rate | 0.4376 |
| sharpe_ratio | -6.0399 |
| sortino_ratio | -2.4548 |
| max_drawdown | 0.8065 |
| cagr | -0.6943 |
| net_avg_win | 44.3242 |
| net_avg_loss | -64.4611 |
| avg_hold_time_bars | 11.3370 |
| exposure | 0.4318 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
