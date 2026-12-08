# EMA Hourly Continuation — NPC/USDT P8_144

**Symbol:** NPC/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 363 |
| net_profit_factor | 0.6192 |
| net_win_rate | 0.4545 |
| gross_profit_factor | 0.8327 |
| gross_win_rate | 0.4601 |
| sharpe_ratio | -3.6999 |
| sortino_ratio | -1.3334 |
| max_drawdown | 0.5928 |
| cagr | -0.4750 |
| net_avg_win | 57.7752 |
| net_avg_loss | -77.7561 |
| avg_hold_time_bars | 21.5813 |
| exposure | 0.6528 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
