# EMA Hourly Continuation — ALEPH/USDT P21_55

**Symbol:** ALEPH/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 410 |
| net_profit_factor | 0.3077 |
| net_win_rate | 0.3732 |
| gross_profit_factor | 0.5901 |
| gross_win_rate | 0.3976 |
| sharpe_ratio | -8.9906 |
| sortino_ratio | -3.4610 |
| max_drawdown | 0.9118 |
| cagr | -0.8270 |
| net_avg_win | 26.4195 |
| net_avg_loss | -51.1214 |
| avg_hold_time_bars | 6.3220 |
| exposure | 0.2160 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
