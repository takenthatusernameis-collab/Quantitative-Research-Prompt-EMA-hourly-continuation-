# EMA Hourly Continuation — QTUM/USDT P50_55

**Symbol:** QTUM/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 363 |
| net_profit_factor | 0.2600 |
| net_win_rate | 0.3636 |
| gross_profit_factor | 0.9205 |
| gross_win_rate | 0.4490 |
| sharpe_ratio | -10.4418 |
| sortino_ratio | -3.9162 |
| max_drawdown | 0.9478 |
| cagr | -0.8819 |
| net_avg_win | 25.1911 |
| net_avg_loss | -55.3631 |
| avg_hold_time_bars | 4.4793 |
| exposure | 0.1355 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
