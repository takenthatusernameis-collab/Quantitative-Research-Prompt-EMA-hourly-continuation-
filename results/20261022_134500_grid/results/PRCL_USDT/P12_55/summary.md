# EMA Hourly Continuation — PRCL/USDT P12_55

**Symbol:** PRCL/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 665 |
| net_profit_factor | 0.5214 |
| net_win_rate | 0.4226 |
| gross_profit_factor | 0.8338 |
| gross_win_rate | 0.4346 |
| sharpe_ratio | -8.1719 |
| sortino_ratio | -3.9755 |
| max_drawdown | 0.9339 |
| cagr | -0.8572 |
| net_avg_win | 36.1315 |
| net_avg_loss | -50.7106 |
| avg_hold_time_bars | 6.3158 |
| exposure | 0.3471 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
