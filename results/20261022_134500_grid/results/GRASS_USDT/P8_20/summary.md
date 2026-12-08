# EMA Hourly Continuation — GRASS/USDT P8_20

**Symbol:** GRASS/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 920 |
| net_profit_factor | 0.4499 |
| net_win_rate | 0.4424 |
| gross_profit_factor | 0.8365 |
| gross_win_rate | 0.4554 |
| sharpe_ratio | -9.8609 |
| sortino_ratio | -5.6769 |
| max_drawdown | 0.9789 |
| cagr | -0.9393 |
| net_avg_win | 19.6611 |
| net_avg_loss | -34.6717 |
| avg_hold_time_bars | 2.9554 |
| exposure | 0.2266 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
