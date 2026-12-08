# EMA Hourly Continuation — GODS/USDT P8_26

**Symbol:** GODS/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 636 |
| net_profit_factor | 0.3324 |
| net_win_rate | 0.4403 |
| gross_profit_factor | 0.8211 |
| gross_win_rate | 0.4937 |
| sharpe_ratio | -9.3266 |
| sortino_ratio | -4.4907 |
| max_drawdown | 0.9574 |
| cagr | -0.8957 |
| net_avg_win | 16.9783 |
| net_avg_loss | -40.1738 |
| avg_hold_time_bars | 5.2987 |
| exposure | 0.2808 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
