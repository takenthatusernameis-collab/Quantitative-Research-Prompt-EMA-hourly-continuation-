# EMA Hourly Continuation — GODS/USDT P12_50

**Symbol:** GODS/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 495 |
| net_profit_factor | 0.4199 |
| net_win_rate | 0.4707 |
| gross_profit_factor | 0.8576 |
| gross_win_rate | 0.5030 |
| sharpe_ratio | -6.2089 |
| sortino_ratio | -2.6199 |
| max_drawdown | 0.8303 |
| cagr | -0.7243 |
| net_avg_win | 25.7470 |
| net_avg_loss | -54.5309 |
| avg_hold_time_bars | 7.6242 |
| exposure | 0.3145 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
