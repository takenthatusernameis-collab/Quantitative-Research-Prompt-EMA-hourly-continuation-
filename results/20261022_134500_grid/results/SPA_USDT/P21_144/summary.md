# EMA Hourly Continuation — SPA/USDT P21_144

**Symbol:** SPA/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 309 |
| net_profit_factor | 0.4395 |
| net_win_rate | 0.4272 |
| gross_profit_factor | 0.7479 |
| gross_win_rate | 0.4337 |
| sharpe_ratio | -5.6348 |
| sortino_ratio | -1.8849 |
| max_drawdown | 0.7273 |
| cagr | -0.6017 |
| net_avg_win | 42.5713 |
| net_avg_loss | -72.2331 |
| avg_hold_time_bars | 19.4595 |
| exposure | 0.5011 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
