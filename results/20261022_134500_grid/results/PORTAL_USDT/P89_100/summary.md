# EMA Hourly Continuation — PORTAL/USDT P89_100

**Symbol:** PORTAL/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 389 |
| net_profit_factor | 0.2974 |
| net_win_rate | 0.3985 |
| gross_profit_factor | 0.7984 |
| gross_win_rate | 0.4524 |
| sharpe_ratio | -9.0326 |
| sortino_ratio | -3.4869 |
| max_drawdown | 0.9095 |
| cagr | -0.8246 |
| net_avg_win | 24.7937 |
| net_avg_loss | -55.2210 |
| avg_hold_time_bars | 2.3111 |
| exposure | 0.0749 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
