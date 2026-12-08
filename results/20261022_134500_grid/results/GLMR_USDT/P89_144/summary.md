# EMA Hourly Continuation — GLMR/USDT P89_144

**Symbol:** GLMR/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 301 |
| net_profit_factor | 0.4332 |
| net_win_rate | 0.3854 |
| gross_profit_factor | 0.7287 |
| gross_win_rate | 0.3953 |
| sharpe_ratio | -6.3652 |
| sortino_ratio | -2.1032 |
| max_drawdown | 0.7521 |
| cagr | -0.6362 |
| net_avg_win | 49.3939 |
| net_avg_loss | -71.4955 |
| avg_hold_time_bars | 7.6977 |
| exposure | 0.1931 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
