# EMA Hourly Continuation — QTUM/USDT P34_50

**Symbol:** QTUM/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 408 |
| net_profit_factor | 0.4216 |
| net_win_rate | 0.4461 |
| gross_profit_factor | 1.0055 |
| gross_win_rate | 0.4706 |
| sharpe_ratio | -8.0794 |
| sortino_ratio | -3.1298 |
| max_drawdown | 0.8918 |
| cagr | -0.7989 |
| net_avg_win | 35.6058 |
| net_avg_loss | -68.0055 |
| avg_hold_time_bars | 5.8922 |
| exposure | 0.2003 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
