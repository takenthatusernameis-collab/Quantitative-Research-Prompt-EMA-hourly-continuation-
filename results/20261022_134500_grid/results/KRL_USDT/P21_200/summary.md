# EMA Hourly Continuation — KRL/USDT P21_200

**Symbol:** KRL/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 112 |
| net_profit_factor | 0.5385 |
| net_win_rate | 0.5268 |
| gross_profit_factor | 1.1419 |
| gross_win_rate | 0.5357 |
| sharpe_ratio | -2.5851 |
| sortino_ratio | -0.5049 |
| max_drawdown | 0.3529 |
| cagr | -0.2366 |
| net_avg_win | 61.1441 |
| net_avg_loss | -126.3992 |
| avg_hold_time_bars | 71.0446 |
| exposure | 0.6631 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
