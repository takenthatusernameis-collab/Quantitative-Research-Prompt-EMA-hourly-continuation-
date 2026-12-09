# EMA Hourly Continuation — ZEUS/USDT P55_144

**Symbol:** ZEUS/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 424 |
| net_profit_factor | 0.4637 |
| net_win_rate | 0.3396 |
| gross_profit_factor | 0.6393 |
| gross_win_rate | 0.3396 |
| sharpe_ratio | -8.5435 |
| sortino_ratio | -3.3452 |
| max_drawdown | 0.8953 |
| cagr | -0.7997 |
| net_avg_win | 53.3969 |
| net_avg_loss | -59.2272 |
| avg_hold_time_bars | 8.0660 |
| exposure | 0.2850 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
