# EMA Hourly Continuation — GLMR/USDT P8_200

**Symbol:** GLMR/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 198 |
| net_profit_factor | 0.5900 |
| net_win_rate | 0.4192 |
| gross_profit_factor | 0.7744 |
| gross_win_rate | 0.4293 |
| sharpe_ratio | -3.2875 |
| sortino_ratio | -0.8818 |
| max_drawdown | 0.4452 |
| cagr | -0.3380 |
| net_avg_win | 74.8381 |
| net_avg_loss | -91.5461 |
| avg_hold_time_bars | 50.2879 |
| exposure | 0.8297 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
