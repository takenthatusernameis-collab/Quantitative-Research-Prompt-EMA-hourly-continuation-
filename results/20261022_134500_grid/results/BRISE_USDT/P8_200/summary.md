# EMA Hourly Continuation — BRISE/USDT P8_200

**Symbol:** BRISE/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 261 |
| net_profit_factor | 0.4527 |
| net_win_rate | 0.3793 |
| gross_profit_factor | 0.6081 |
| gross_win_rate | 0.3793 |
| sharpe_ratio | -5.1950 |
| sortino_ratio | -1.6045 |
| max_drawdown | 0.6702 |
| cagr | -0.5292 |
| net_avg_win | 53.7804 |
| net_avg_loss | -72.5960 |
| avg_hold_time_bars | 37.4291 |
| exposure | 0.8141 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
