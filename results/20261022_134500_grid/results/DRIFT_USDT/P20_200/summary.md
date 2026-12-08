# EMA Hourly Continuation — DRIFT/USDT P20_200

**Symbol:** DRIFT/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 135 |
| net_profit_factor | 1.0428 |
| net_win_rate | 0.5704 |
| gross_profit_factor | 1.3600 |
| gross_win_rate | 0.5778 |
| sharpe_ratio | 0.2616 |
| sortino_ratio | 0.0601 |
| max_drawdown | 0.1371 |
| cagr | 0.0212 |
| net_avg_win | 92.3179 |
| net_avg_loss | -117.5297 |
| avg_hold_time_bars | 63.8370 |
| exposure | 0.7182 |

Decision label: exploratory signal


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
