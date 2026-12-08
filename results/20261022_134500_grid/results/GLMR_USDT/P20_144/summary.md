# EMA Hourly Continuation — GLMR/USDT P20_144

**Symbol:** GLMR/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.6542 |
| net_win_rate | 0.4762 |
| gross_profit_factor | 0.9212 |
| gross_win_rate | 0.4825 |
| sharpe_ratio | -3.0159 |
| sortino_ratio | -1.0251 |
| max_drawdown | 0.4867 |
| cagr | -0.3810 |
| net_avg_win | 60.7536 |
| net_avg_loss | -84.4203 |
| avg_hold_time_bars | 21.8540 |
| exposure | 0.5737 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
