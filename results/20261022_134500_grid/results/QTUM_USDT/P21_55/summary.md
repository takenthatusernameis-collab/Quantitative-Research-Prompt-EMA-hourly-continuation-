# EMA Hourly Continuation — QTUM/USDT P21_55

**Symbol:** QTUM/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 386 |
| net_profit_factor | 0.5157 |
| net_win_rate | 0.4611 |
| gross_profit_factor | 0.9698 |
| gross_win_rate | 0.4767 |
| sharpe_ratio | -5.8987 |
| sortino_ratio | -2.2128 |
| max_drawdown | 0.7789 |
| cagr | -0.6604 |
| net_avg_win | 46.2002 |
| net_avg_loss | -76.6624 |
| avg_hold_time_bars | 10.0829 |
| exposure | 0.3243 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
