# EMA Hourly Continuation — GRASS/USDT P21_55

**Symbol:** GRASS/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 508 |
| net_profit_factor | 0.6010 |
| net_win_rate | 0.4783 |
| gross_profit_factor | 1.0091 |
| gross_win_rate | 0.4961 |
| sharpe_ratio | -4.8137 |
| sortino_ratio | -2.0598 |
| max_drawdown | 0.7511 |
| cagr | -0.6303 |
| net_avg_win | 46.1237 |
| net_avg_loss | -70.3731 |
| avg_hold_time_bars | 6.8445 |
| exposure | 0.2898 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
