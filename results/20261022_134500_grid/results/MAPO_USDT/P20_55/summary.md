# EMA Hourly Continuation — MAPO/USDT P20_55

**Symbol:** MAPO/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 448 |
| net_profit_factor | 0.2156 |
| net_win_rate | 0.3080 |
| gross_profit_factor | 0.8458 |
| gross_win_rate | 0.3594 |
| sharpe_ratio | -13.5448 |
| sortino_ratio | -5.7436 |
| max_drawdown | 0.9880 |
| cagr | -0.9602 |
| net_avg_win | 19.6755 |
| net_avg_loss | -40.6274 |
| avg_hold_time_bars | 8.0000 |
| exposure | 0.2987 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
