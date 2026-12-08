# EMA Hourly Continuation — GLMR/USDT P34_89

**Symbol:** GLMR/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 481 |
| net_profit_factor | 0.4624 |
| net_win_rate | 0.4137 |
| gross_profit_factor | 0.7924 |
| gross_win_rate | 0.4283 |
| sharpe_ratio | -7.2386 |
| sortino_ratio | -3.0295 |
| max_drawdown | 0.8672 |
| cagr | -0.7678 |
| net_avg_win | 37.3678 |
| net_avg_loss | -57.0311 |
| avg_hold_time_bars | 6.2807 |
| exposure | 0.2517 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
