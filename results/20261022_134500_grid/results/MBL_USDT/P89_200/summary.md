# EMA Hourly Continuation — MBL/USDT P89_200

**Symbol:** MBL/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 293 |
| net_profit_factor | 0.2856 |
| net_win_rate | 0.3345 |
| gross_profit_factor | 0.5353 |
| gross_win_rate | 0.3447 |
| sharpe_ratio | -8.4339 |
| sortino_ratio | -2.7767 |
| max_drawdown | 0.8572 |
| cagr | -0.7510 |
| net_avg_win | 34.8224 |
| net_avg_loss | -61.2665 |
| avg_hold_time_bars | 10.0341 |
| exposure | 0.2430 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
