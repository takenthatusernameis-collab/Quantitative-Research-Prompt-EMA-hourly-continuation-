# EMA Hourly Continuation — GLMR/USDT P55_100

**Symbol:** GLMR/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 435 |
| net_profit_factor | 0.3879 |
| net_win_rate | 0.3724 |
| gross_profit_factor | 0.6939 |
| gross_win_rate | 0.3885 |
| sharpe_ratio | -8.4749 |
| sortino_ratio | -3.3747 |
| max_drawdown | 0.8977 |
| cagr | -0.8082 |
| net_avg_win | 35.0409 |
| net_avg_loss | -53.6088 |
| avg_hold_time_bars | 5.3356 |
| exposure | 0.1934 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
