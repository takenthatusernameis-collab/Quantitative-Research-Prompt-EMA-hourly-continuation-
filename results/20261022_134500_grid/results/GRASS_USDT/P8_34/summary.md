# EMA Hourly Continuation — GRASS/USDT P8_34

**Symbol:** GRASS/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 777 |
| net_profit_factor | 0.5699 |
| net_win_rate | 0.4749 |
| gross_profit_factor | 0.9432 |
| gross_win_rate | 0.4813 |
| sharpe_ratio | -6.5745 |
| sortino_ratio | -3.4812 |
| max_drawdown | 0.9059 |
| cagr | -0.8150 |
| net_avg_win | 32.3503 |
| net_avg_loss | -51.3378 |
| avg_hold_time_bars | 5.4118 |
| exposure | 0.3504 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
