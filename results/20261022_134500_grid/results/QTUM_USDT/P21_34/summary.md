# EMA Hourly Continuation — QTUM/USDT P21_34

**Symbol:** QTUM/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 472 |
| net_profit_factor | 0.3736 |
| net_win_rate | 0.4025 |
| gross_profit_factor | 0.9013 |
| gross_win_rate | 0.4555 |
| sharpe_ratio | -9.4246 |
| sortino_ratio | -3.9597 |
| max_drawdown | 0.9350 |
| cagr | -0.8630 |
| net_avg_win | 29.3300 |
| net_avg_loss | -52.8930 |
| avg_hold_time_bars | 5.6314 |
| exposure | 0.2215 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
