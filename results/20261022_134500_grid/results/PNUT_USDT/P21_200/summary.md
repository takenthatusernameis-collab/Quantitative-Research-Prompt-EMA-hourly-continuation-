# EMA Hourly Continuation — PNUT/USDT P21_200

**Symbol:** PNUT/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 135 |
| net_profit_factor | 0.6174 |
| net_win_rate | 0.4519 |
| gross_profit_factor | 0.8535 |
| gross_win_rate | 0.4593 |
| sharpe_ratio | -2.3306 |
| sortino_ratio | -0.5098 |
| max_drawdown | 0.3100 |
| cagr | -0.2165 |
| net_avg_win | 75.6611 |
| net_avg_loss | -101.0201 |
| avg_hold_time_bars | 64.9111 |
| exposure | 0.7243 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
