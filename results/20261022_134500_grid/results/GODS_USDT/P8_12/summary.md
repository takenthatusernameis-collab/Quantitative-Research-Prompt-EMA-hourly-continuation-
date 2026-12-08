# EMA Hourly Continuation — GODS/USDT P8_12

**Symbol:** GODS/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 723 |
| net_profit_factor | 0.2517 |
| net_win_rate | 0.3734 |
| gross_profit_factor | 0.8626 |
| gross_win_rate | 0.4799 |
| sharpe_ratio | -14.9386 |
| sortino_ratio | -7.9465 |
| max_drawdown | 0.9971 |
| cagr | -0.9858 |
| net_avg_win | 12.4180 |
| net_avg_loss | -29.4118 |
| avg_hold_time_bars | 2.9115 |
| exposure | 0.1754 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
