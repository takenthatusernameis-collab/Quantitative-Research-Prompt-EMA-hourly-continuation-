# EMA Hourly Continuation — SWELL/USDT P20_200

**Symbol:** SWELL/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 314 |
| net_profit_factor | 0.5398 |
| net_win_rate | 0.4076 |
| gross_profit_factor | 0.7376 |
| gross_win_rate | 0.4076 |
| sharpe_ratio | -5.1219 |
| sortino_ratio | -1.7173 |
| max_drawdown | 0.7028 |
| cagr | -0.5614 |
| net_avg_win | 61.9990 |
| net_avg_loss | -79.0451 |
| avg_hold_time_bars | 23.0764 |
| exposure | 0.6038 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
