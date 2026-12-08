# EMA Hourly Continuation — LUMIA/USDT P55_144

**Symbol:** LUMIA/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 235 |
| net_profit_factor | 0.6692 |
| net_win_rate | 0.4979 |
| gross_profit_factor | 1.0048 |
| gross_win_rate | 0.5021 |
| sharpe_ratio | -2.5265 |
| sortino_ratio | -0.7314 |
| max_drawdown | 0.4323 |
| cagr | -0.2978 |
| net_avg_win | 66.7993 |
| net_avg_loss | -98.9756 |
| avg_hold_time_bars | 17.0340 |
| exposure | 0.3309 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
