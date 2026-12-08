# EMA Hourly Continuation — GODS/USDT P50_55

**Symbol:** GODS/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 341 |
| net_profit_factor | 0.1732 |
| net_win_rate | 0.3490 |
| gross_profit_factor | 0.6924 |
| gross_win_rate | 0.4487 |
| sharpe_ratio | -10.9174 |
| sortino_ratio | -4.0341 |
| max_drawdown | 0.9503 |
| cagr | -0.8883 |
| net_avg_win | 16.7240 |
| net_avg_loss | -51.7717 |
| avg_hold_time_bars | 3.1818 |
| exposure | 0.0904 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
