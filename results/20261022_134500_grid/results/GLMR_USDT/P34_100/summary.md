# EMA Hourly Continuation — GLMR/USDT P34_100

**Symbol:** GLMR/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 459 |
| net_profit_factor | 0.4766 |
| net_win_rate | 0.4161 |
| gross_profit_factor | 0.7987 |
| gross_win_rate | 0.4292 |
| sharpe_ratio | -6.8645 |
| sortino_ratio | -2.7808 |
| max_drawdown | 0.8495 |
| cagr | -0.7443 |
| net_avg_win | 40.3168 |
| net_avg_loss | -60.2833 |
| avg_hold_time_bars | 7.3007 |
| exposure | 0.2792 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
