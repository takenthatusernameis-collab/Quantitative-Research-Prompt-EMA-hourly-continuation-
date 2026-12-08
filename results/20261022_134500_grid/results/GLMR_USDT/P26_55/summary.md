# EMA Hourly Continuation — GLMR/USDT P26_55

**Symbol:** GLMR/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 609 |
| net_profit_factor | 0.4001 |
| net_win_rate | 0.4039 |
| gross_profit_factor | 0.7788 |
| gross_win_rate | 0.4204 |
| sharpe_ratio | -9.5012 |
| sortino_ratio | -4.4783 |
| max_drawdown | 0.9532 |
| cagr | -0.8900 |
| net_avg_win | 25.7958 |
| net_avg_loss | -43.6892 |
| avg_hold_time_bars | 3.8243 |
| exposure | 0.1941 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
