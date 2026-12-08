# EMA Hourly Continuation — POND/USDT P20_26

**Symbol:** POND/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 712 |
| net_profit_factor | 0.2073 |
| net_win_rate | 0.3076 |
| gross_profit_factor | 0.7334 |
| gross_win_rate | 0.3497 |
| sharpe_ratio | -16.2031 |
| sortino_ratio | -8.4556 |
| max_drawdown | 0.9978 |
| cagr | -0.9883 |
| net_avg_win | 11.9175 |
| net_avg_loss | -25.5319 |
| avg_hold_time_bars | 2.6404 |
| exposure | 0.1567 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
