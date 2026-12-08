# EMA Hourly Continuation — HMSTR/USDT P89_100

**Symbol:** HMSTR/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 386 |
| net_profit_factor | 0.2175 |
| net_win_rate | 0.3342 |
| gross_profit_factor | 0.5926 |
| gross_win_rate | 0.3731 |
| sharpe_ratio | -11.4576 |
| sortino_ratio | -4.5073 |
| max_drawdown | 0.9599 |
| cagr | -0.9045 |
| net_avg_win | 20.6869 |
| net_avg_loss | -47.7349 |
| avg_hold_time_bars | 1.8057 |
| exposure | 0.0581 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
