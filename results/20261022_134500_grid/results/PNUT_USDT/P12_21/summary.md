# EMA Hourly Continuation — PNUT/USDT P12_21

**Symbol:** PNUT/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 813 |
| net_profit_factor | 0.3559 |
| net_win_rate | 0.3985 |
| gross_profit_factor | 0.8540 |
| gross_win_rate | 0.4367 |
| sharpe_ratio | -13.1393 |
| sortino_ratio | -7.1661 |
| max_drawdown | 0.9939 |
| cagr | -0.9750 |
| net_avg_win | 16.9509 |
| net_avg_loss | -31.5561 |
| avg_hold_time_bars | 2.6310 |
| exposure | 0.1768 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
