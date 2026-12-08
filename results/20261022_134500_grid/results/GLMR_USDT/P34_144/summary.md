# EMA Hourly Continuation — GLMR/USDT P34_144

**Symbol:** GLMR/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 345 |
| net_profit_factor | 0.5534 |
| net_win_rate | 0.4406 |
| gross_profit_factor | 0.8099 |
| gross_win_rate | 0.4464 |
| sharpe_ratio | -4.5662 |
| sortino_ratio | -1.6235 |
| max_drawdown | 0.6514 |
| cagr | -0.5334 |
| net_avg_win | 52.8263 |
| net_avg_loss | -75.1782 |
| avg_hold_time_bars | 14.8493 |
| exposure | 0.4269 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
