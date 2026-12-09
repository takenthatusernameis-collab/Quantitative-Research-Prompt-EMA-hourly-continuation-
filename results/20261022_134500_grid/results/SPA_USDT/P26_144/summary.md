# EMA Hourly Continuation — SPA/USDT P26_144

**Symbol:** SPA/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 295 |
| net_profit_factor | 0.4356 |
| net_win_rate | 0.4271 |
| gross_profit_factor | 0.7527 |
| gross_win_rate | 0.4339 |
| sharpe_ratio | -5.5996 |
| sortino_ratio | -1.8283 |
| max_drawdown | 0.7214 |
| cagr | -0.5911 |
| net_avg_win | 43.2650 |
| net_avg_loss | -74.0479 |
| avg_hold_time_bars | 20.4237 |
| exposure | 0.5021 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
