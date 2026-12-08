# EMA Hourly Continuation — PORTAL/USDT P21_144

**Symbol:** PORTAL/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 390 |
| net_profit_factor | 0.6342 |
| net_win_rate | 0.4641 |
| gross_profit_factor | 0.9001 |
| gross_win_rate | 0.4667 |
| sharpe_ratio | -3.9617 |
| sortino_ratio | -1.5015 |
| max_drawdown | 0.6343 |
| cagr | -0.5039 |
| net_avg_win | 59.1256 |
| net_avg_loss | -80.7331 |
| avg_hold_time_bars | 14.8615 |
| exposure | 0.4830 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
