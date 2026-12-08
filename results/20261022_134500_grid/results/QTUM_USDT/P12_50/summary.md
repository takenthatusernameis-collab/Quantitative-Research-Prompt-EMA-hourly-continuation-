# EMA Hourly Continuation — QTUM/USDT P12_50

**Symbol:** QTUM/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 421 |
| net_profit_factor | 0.4878 |
| net_win_rate | 0.4537 |
| gross_profit_factor | 0.8495 |
| gross_win_rate | 0.4584 |
| sharpe_ratio | -6.1993 |
| sortino_ratio | -2.4127 |
| max_drawdown | 0.8072 |
| cagr | -0.6943 |
| net_avg_win | 40.0348 |
| net_avg_loss | -68.1500 |
| avg_hold_time_bars | 11.9952 |
| exposure | 0.4208 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
