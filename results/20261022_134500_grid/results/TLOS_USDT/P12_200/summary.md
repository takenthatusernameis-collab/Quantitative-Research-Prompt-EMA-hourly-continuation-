# EMA Hourly Continuation — TLOS/USDT P12_200

**Symbol:** TLOS/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 121 |
| net_profit_factor | 0.9983 |
| net_win_rate | 0.5785 |
| gross_profit_factor | 1.3390 |
| gross_win_rate | 0.5785 |
| sharpe_ratio | 0.0415 |
| sortino_ratio | 0.0087 |
| max_drawdown | 0.1968 |
| cagr | -0.0007 |
| net_avg_win | 84.4733 |
| net_avg_loss | -116.1392 |
| avg_hold_time_bars | 76.9752 |
| exposure | 0.7762 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
