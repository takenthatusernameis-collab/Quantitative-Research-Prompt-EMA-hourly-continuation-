# EMA Hourly Continuation — ZEUS/USDT P21_50

**Symbol:** ZEUS/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 748 |
| net_profit_factor | 0.4778 |
| net_win_rate | 0.3529 |
| gross_profit_factor | 0.7763 |
| gross_win_rate | 0.3623 |
| sharpe_ratio | -11.9046 |
| sortino_ratio | -6.2033 |
| max_drawdown | 0.9851 |
| cagr | -0.9526 |
| net_avg_win | 34.1248 |
| net_avg_loss | -38.9574 |
| avg_hold_time_bars | 3.5080 |
| exposure | 0.2187 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
