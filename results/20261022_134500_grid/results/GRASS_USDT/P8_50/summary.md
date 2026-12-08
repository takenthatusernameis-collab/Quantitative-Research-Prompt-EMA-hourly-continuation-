# EMA Hourly Continuation — GRASS/USDT P8_50

**Symbol:** GRASS/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 578 |
| net_profit_factor | 0.6130 |
| net_win_rate | 0.4879 |
| gross_profit_factor | 0.9236 |
| gross_win_rate | 0.4896 |
| sharpe_ratio | -4.5437 |
| sortino_ratio | -2.0764 |
| max_drawdown | 0.7601 |
| cagr | -0.6308 |
| net_avg_win | 41.8208 |
| net_avg_loss | -64.9968 |
| avg_hold_time_bars | 10.2301 |
| exposure | 0.4928 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
