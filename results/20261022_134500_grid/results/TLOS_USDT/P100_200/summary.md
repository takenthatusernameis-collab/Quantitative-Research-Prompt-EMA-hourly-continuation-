# EMA Hourly Continuation — TLOS/USDT P100_200

**Symbol:** TLOS/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 104 |
| net_profit_factor | 0.4519 |
| net_win_rate | 0.4615 |
| gross_profit_factor | 0.8555 |
| gross_win_rate | 0.4712 |
| sharpe_ratio | -3.0055 |
| sortino_ratio | -0.5827 |
| max_drawdown | 0.3525 |
| cagr | -0.2509 |
| net_avg_win | 56.1206 |
| net_avg_loss | -106.4563 |
| avg_hold_time_bars | 19.4519 |
| exposure | 0.1686 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
