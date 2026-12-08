# EMA Hourly Continuation — LUMIA/USDT P21_89

**Symbol:** LUMIA/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 328 |
| net_profit_factor | 0.6715 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 0.9865 |
| gross_win_rate | 0.5061 |
| sharpe_ratio | -2.7001 |
| sortino_ratio | -0.9310 |
| max_drawdown | 0.5044 |
| cagr | -0.3571 |
| net_avg_win | 56.9263 |
| net_avg_loss | -84.7762 |
| avg_hold_time_bars | 18.6890 |
| exposure | 0.5067 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
