# EMA Hourly Continuation — PONKE/USDT P21_144

**Symbol:** PONKE/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 334 |
| net_profit_factor | 0.5471 |
| net_win_rate | 0.4251 |
| gross_profit_factor | 0.8060 |
| gross_win_rate | 0.4311 |
| sharpe_ratio | -5.0970 |
| sortino_ratio | -1.7437 |
| max_drawdown | 0.6960 |
| cagr | -0.5755 |
| net_avg_win | 59.0158 |
| net_avg_loss | -79.7791 |
| avg_hold_time_bars | 21.0928 |
| exposure | 0.5823 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
