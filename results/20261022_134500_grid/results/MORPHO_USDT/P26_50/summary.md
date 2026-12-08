# EMA Hourly Continuation — MORPHO/USDT P26_50

**Symbol:** MORPHO/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 507 |
| net_profit_factor | 0.4014 |
| net_win_rate | 0.4260 |
| gross_profit_factor | 0.8250 |
| gross_win_rate | 0.4398 |
| sharpe_ratio | -8.8166 |
| sortino_ratio | -3.8041 |
| max_drawdown | 0.9298 |
| cagr | -0.8535 |
| net_avg_win | 28.8049 |
| net_avg_loss | -53.2713 |
| avg_hold_time_bars | 3.3708 |
| exposure | 0.1424 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
