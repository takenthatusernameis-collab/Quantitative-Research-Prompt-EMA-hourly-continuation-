# EMA Hourly Continuation — NAKA/USDT P12_200

**Symbol:** NAKA/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 193 |
| net_profit_factor | 0.7887 |
| net_win_rate | 0.5285 |
| gross_profit_factor | 1.1424 |
| gross_win_rate | 0.5285 |
| sharpe_ratio | -1.5045 |
| sortino_ratio | -0.3901 |
| max_drawdown | 0.3697 |
| cagr | -0.1786 |
| net_avg_win | 86.4453 |
| net_avg_loss | -122.8583 |
| avg_hold_time_bars | 46.3420 |
| exposure | 0.7453 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
