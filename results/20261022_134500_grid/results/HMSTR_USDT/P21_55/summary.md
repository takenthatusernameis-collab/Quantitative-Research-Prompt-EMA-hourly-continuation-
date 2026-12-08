# EMA Hourly Continuation — HMSTR/USDT P21_55

**Symbol:** HMSTR/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 564 |
| net_profit_factor | 0.4393 |
| net_win_rate | 0.4397 |
| gross_profit_factor | 0.8247 |
| gross_win_rate | 0.4574 |
| sharpe_ratio | -8.0238 |
| sortino_ratio | -3.6392 |
| max_drawdown | 0.9230 |
| cagr | -0.8343 |
| net_avg_win | 28.9046 |
| net_avg_loss | -51.6335 |
| avg_hold_time_bars | 5.1277 |
| exposure | 0.2410 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
