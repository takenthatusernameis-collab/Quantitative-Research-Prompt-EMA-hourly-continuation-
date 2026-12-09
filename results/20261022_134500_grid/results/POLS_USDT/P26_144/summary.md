# EMA Hourly Continuation — POLS/USDT P26_144

**Symbol:** POLS/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 400 |
| net_profit_factor | 0.3538 |
| net_win_rate | 0.3400 |
| gross_profit_factor | 0.5392 |
| gross_win_rate | 0.3500 |
| sharpe_ratio | -8.5721 |
| sortino_ratio | -3.2728 |
| max_drawdown | 0.8958 |
| cagr | -0.7941 |
| net_avg_win | 35.6344 |
| net_avg_loss | -51.8884 |
| avg_hold_time_bars | 14.6600 |
| exposure | 0.4887 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
