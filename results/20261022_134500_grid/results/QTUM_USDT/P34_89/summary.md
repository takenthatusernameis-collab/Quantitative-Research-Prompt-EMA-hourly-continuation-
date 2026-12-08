# EMA Hourly Continuation — QTUM/USDT P34_89

**Symbol:** QTUM/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 313 |
| net_profit_factor | 0.5048 |
| net_win_rate | 0.4473 |
| gross_profit_factor | 0.9083 |
| gross_win_rate | 0.4665 |
| sharpe_ratio | -5.2755 |
| sortino_ratio | -1.7843 |
| max_drawdown | 0.7088 |
| cagr | -0.5815 |
| net_avg_win | 50.7281 |
| net_avg_loss | -81.3240 |
| avg_hold_time_bars | 12.3195 |
| exposure | 0.3213 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
