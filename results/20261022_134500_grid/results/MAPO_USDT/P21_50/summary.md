# EMA Hourly Continuation — MAPO/USDT P21_50

**Symbol:** MAPO/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 463 |
| net_profit_factor | 0.1646 |
| net_win_rate | 0.2981 |
| gross_profit_factor | 0.7562 |
| gross_win_rate | 0.3564 |
| sharpe_ratio | -14.3346 |
| sortino_ratio | -6.2552 |
| max_drawdown | 0.9920 |
| cagr | -0.9703 |
| net_avg_win | 14.1641 |
| net_avg_loss | -36.5347 |
| avg_hold_time_bars | 7.1965 |
| exposure | 0.2777 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
