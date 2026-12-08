# EMA Hourly Continuation — BANANA/USDT P144_200

**Symbol:** BANANA/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 204 |
| net_profit_factor | 0.5954 |
| net_win_rate | 0.5196 |
| gross_profit_factor | 1.1006 |
| gross_win_rate | 0.5343 |
| sharpe_ratio | -2.9398 |
| sortino_ratio | -0.8113 |
| max_drawdown | 0.4392 |
| cagr | -0.3188 |
| net_avg_win | 57.1227 |
| net_avg_loss | -103.7692 |
| avg_hold_time_bars | 6.8382 |
| exposure | 0.1153 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
