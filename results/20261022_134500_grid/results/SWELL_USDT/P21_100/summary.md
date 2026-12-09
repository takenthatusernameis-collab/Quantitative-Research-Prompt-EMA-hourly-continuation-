# EMA Hourly Continuation — SWELL/USDT P21_100

**Symbol:** SWELL/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 440 |
| net_profit_factor | 0.5322 |
| net_win_rate | 0.4159 |
| gross_profit_factor | 0.7861 |
| gross_win_rate | 0.4250 |
| sharpe_ratio | -6.1507 |
| sortino_ratio | -2.4542 |
| max_drawdown | 0.8207 |
| cagr | -0.6932 |
| net_avg_win | 49.8562 |
| net_avg_loss | -66.6996 |
| avg_hold_time_bars | 10.5091 |
| exposure | 0.3853 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
