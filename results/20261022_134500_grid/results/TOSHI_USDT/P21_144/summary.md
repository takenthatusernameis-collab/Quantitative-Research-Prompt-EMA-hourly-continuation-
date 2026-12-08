# EMA Hourly Continuation — TOSHI/USDT P21_144

**Symbol:** TOSHI/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 317 |
| net_profit_factor | 0.6438 |
| net_win_rate | 0.4732 |
| gross_profit_factor | 0.9299 |
| gross_win_rate | 0.4795 |
| sharpe_ratio | -3.3897 |
| sortino_ratio | -1.1436 |
| max_drawdown | 0.5726 |
| cagr | -0.4213 |
| net_avg_win | 63.8886 |
| net_avg_loss | -89.1318 |
| avg_hold_time_bars | 20.1356 |
| exposure | 0.5276 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
