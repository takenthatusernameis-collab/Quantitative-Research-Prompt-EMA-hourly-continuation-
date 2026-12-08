# EMA Hourly Continuation — SUPRA/USDT P8_55

**Symbol:** SUPRA/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 826 |
| net_profit_factor | 0.6480 |
| net_win_rate | 0.4346 |
| gross_profit_factor | 0.9199 |
| gross_win_rate | 0.4395 |
| sharpe_ratio | -7.2681 |
| sortino_ratio | -3.9677 |
| max_drawdown | 0.9308 |
| cagr | -0.8489 |
| net_avg_win | 47.4277 |
| net_avg_loss | -56.2644 |
| avg_hold_time_bars | 5.5412 |
| exposure | 0.3814 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
