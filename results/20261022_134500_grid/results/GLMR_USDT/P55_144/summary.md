# EMA Hourly Continuation — GLMR/USDT P55_144

**Symbol:** GLMR/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 338 |
| net_profit_factor | 0.4244 |
| net_win_rate | 0.3757 |
| gross_profit_factor | 0.6692 |
| gross_win_rate | 0.3876 |
| sharpe_ratio | -6.7164 |
| sortino_ratio | -2.3565 |
| max_drawdown | 0.7863 |
| cagr | -0.6736 |
| net_avg_win | 45.5222 |
| net_avg_loss | -64.5668 |
| avg_hold_time_bars | 11.3402 |
| exposure | 0.3194 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
