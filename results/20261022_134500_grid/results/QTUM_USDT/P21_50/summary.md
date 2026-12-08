# EMA Hourly Continuation — QTUM/USDT P21_50

**Symbol:** QTUM/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 413 |
| net_profit_factor | 0.5054 |
| net_win_rate | 0.4649 |
| gross_profit_factor | 0.9947 |
| gross_win_rate | 0.4770 |
| sharpe_ratio | -6.4815 |
| sortino_ratio | -2.5173 |
| max_drawdown | 0.8224 |
| cagr | -0.7108 |
| net_avg_win | 43.4964 |
| net_avg_loss | -74.7680 |
| avg_hold_time_bars | 8.1550 |
| exposure | 0.2807 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
