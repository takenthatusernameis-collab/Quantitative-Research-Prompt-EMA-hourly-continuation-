# EMA Hourly Continuation — GLMR/USDT P89_200

**Symbol:** GLMR/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 243 |
| net_profit_factor | 0.5317 |
| net_win_rate | 0.4239 |
| gross_profit_factor | 0.7894 |
| gross_win_rate | 0.4321 |
| sharpe_ratio | -4.1523 |
| sortino_ratio | -1.2312 |
| max_drawdown | 0.5547 |
| cagr | -0.4421 |
| net_avg_win | 60.6582 |
| net_avg_loss | -83.9374 |
| avg_hold_time_bars | 13.6049 |
| exposure | 0.2755 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
