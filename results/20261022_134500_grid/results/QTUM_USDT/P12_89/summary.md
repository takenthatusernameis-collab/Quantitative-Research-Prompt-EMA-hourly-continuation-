# EMA Hourly Continuation — QTUM/USDT P12_89

**Symbol:** QTUM/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 252 |
| net_profit_factor | 0.5888 |
| net_win_rate | 0.4722 |
| gross_profit_factor | 0.9150 |
| gross_win_rate | 0.4762 |
| sharpe_ratio | -3.5523 |
| sortino_ratio | -1.0674 |
| max_drawdown | 0.5275 |
| cagr | -0.4056 |
| net_avg_win | 61.3156 |
| net_avg_loss | -93.1767 |
| avg_hold_time_bars | 30.7381 |
| exposure | 0.6455 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
