# EMA Hourly Continuation — GLMR/USDT P8_55

**Symbol:** GLMR/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 699 |
| net_profit_factor | 0.4404 |
| net_win_rate | 0.4192 |
| gross_profit_factor | 0.7435 |
| gross_win_rate | 0.4263 |
| sharpe_ratio | -8.5546 |
| sortino_ratio | -4.3082 |
| max_drawdown | 0.9451 |
| cagr | -0.8738 |
| net_avg_win | 25.2806 |
| net_avg_loss | -41.4297 |
| avg_hold_time_bars | 7.9814 |
| exposure | 0.4649 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
