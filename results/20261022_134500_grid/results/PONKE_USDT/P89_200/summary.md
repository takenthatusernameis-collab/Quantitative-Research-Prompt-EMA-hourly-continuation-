# EMA Hourly Continuation — PONKE/USDT P89_200

**Symbol:** PONKE/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 285 |
| net_profit_factor | 0.5851 |
| net_win_rate | 0.4351 |
| gross_profit_factor | 0.8536 |
| gross_win_rate | 0.4421 |
| sharpe_ratio | -4.2398 |
| sortino_ratio | -1.3578 |
| max_drawdown | 0.6007 |
| cagr | -0.4743 |
| net_avg_win | 66.9431 |
| net_avg_loss | -88.1148 |
| avg_hold_time_bars | 10.6632 |
| exposure | 0.2512 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
