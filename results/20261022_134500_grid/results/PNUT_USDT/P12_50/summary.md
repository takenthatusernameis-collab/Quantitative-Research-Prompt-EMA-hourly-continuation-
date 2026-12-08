# EMA Hourly Continuation — PNUT/USDT P12_50

**Symbol:** PNUT/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 591 |
| net_profit_factor | 0.5090 |
| net_win_rate | 0.4467 |
| gross_profit_factor | 0.8746 |
| gross_win_rate | 0.4569 |
| sharpe_ratio | -7.3990 |
| sortino_ratio | -3.4140 |
| max_drawdown | 0.9036 |
| cagr | -0.8119 |
| net_avg_win | 35.3613 |
| net_avg_loss | -56.0858 |
| avg_hold_time_bars | 7.1861 |
| exposure | 0.3510 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
