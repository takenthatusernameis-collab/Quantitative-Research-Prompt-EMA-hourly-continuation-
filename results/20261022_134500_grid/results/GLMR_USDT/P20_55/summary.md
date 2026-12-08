# EMA Hourly Continuation — GLMR/USDT P20_55

**Symbol:** GLMR/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 636 |
| net_profit_factor | 0.4220 |
| net_win_rate | 0.4072 |
| gross_profit_factor | 0.7750 |
| gross_win_rate | 0.4230 |
| sharpe_ratio | -9.0713 |
| sortino_ratio | -4.3715 |
| max_drawdown | 0.9467 |
| cagr | -0.8792 |
| net_avg_win | 26.6276 |
| net_avg_loss | -43.3525 |
| avg_hold_time_bars | 4.7579 |
| exposure | 0.2522 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
