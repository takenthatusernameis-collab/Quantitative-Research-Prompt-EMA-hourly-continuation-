# EMA Hourly Continuation — HMSTR/USDT P8_144

**Symbol:** HMSTR/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 222 |
| net_profit_factor | 0.7099 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 0.9958 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -2.1252 |
| sortino_ratio | -0.6011 |
| max_drawdown | 0.3517 |
| cagr | -0.2514 |
| net_avg_win | 72.1917 |
| net_avg_loss | -101.6893 |
| avg_hold_time_bars | 42.5811 |
| exposure | 0.7877 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
