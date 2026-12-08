# EMA Hourly Continuation — GRASS/USDT P50_200

**Symbol:** GRASS/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 255 |
| net_profit_factor | 0.5288 |
| net_win_rate | 0.4235 |
| gross_profit_factor | 0.7263 |
| gross_win_rate | 0.4314 |
| sharpe_ratio | -3.9236 |
| sortino_ratio | -1.1896 |
| max_drawdown | 0.5428 |
| cagr | -0.4294 |
| net_avg_win | 55.7217 |
| net_avg_loss | -77.4245 |
| avg_hold_time_bars | 18.9725 |
| exposure | 0.4032 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
