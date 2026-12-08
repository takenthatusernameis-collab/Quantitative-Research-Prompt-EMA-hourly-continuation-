# EMA Hourly Continuation — MAVIA/USDT P34_100

**Symbol:** MAVIA/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 412 |
| net_profit_factor | 0.5045 |
| net_win_rate | 0.4442 |
| gross_profit_factor | 0.8586 |
| gross_win_rate | 0.4587 |
| sharpe_ratio | -5.8081 |
| sortino_ratio | -2.2447 |
| max_drawdown | 0.7787 |
| cagr | -0.6675 |
| net_avg_win | 43.3301 |
| net_avg_loss | -68.6303 |
| avg_hold_time_bars | 9.1578 |
| exposure | 0.3144 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
