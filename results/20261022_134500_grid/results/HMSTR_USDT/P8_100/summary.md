# EMA Hourly Continuation — HMSTR/USDT P8_100

**Symbol:** HMSTR/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 285 |
| net_profit_factor | 0.6238 |
| net_win_rate | 0.4737 |
| gross_profit_factor | 0.9437 |
| gross_win_rate | 0.4807 |
| sharpe_ratio | -3.5358 |
| sortino_ratio | -1.1286 |
| max_drawdown | 0.5676 |
| cagr | -0.4251 |
| net_avg_win | 65.2965 |
| net_avg_loss | -94.2038 |
| avg_hold_time_bars | 30.9298 |
| exposure | 0.7346 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
