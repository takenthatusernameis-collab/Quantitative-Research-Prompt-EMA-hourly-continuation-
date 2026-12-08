# EMA Hourly Continuation — VERONA/USDT P8_200

**Symbol:** VERONA/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 261 |
| net_profit_factor | 0.6372 |
| net_win_rate | 0.4483 |
| gross_profit_factor | 0.8439 |
| gross_win_rate | 0.4559 |
| sharpe_ratio | -3.0203 |
| sortino_ratio | -0.9339 |
| max_drawdown | 0.4604 |
| cagr | -0.3502 |
| net_avg_win | 66.9340 |
| net_avg_loss | -85.3489 |
| avg_hold_time_bars | 31.5632 |
| exposure | 0.6865 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
