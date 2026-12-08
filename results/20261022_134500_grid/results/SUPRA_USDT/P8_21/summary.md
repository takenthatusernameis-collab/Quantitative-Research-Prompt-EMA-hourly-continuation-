# EMA Hourly Continuation — SUPRA/USDT P8_21

**Symbol:** SUPRA/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1030 |
| net_profit_factor | 0.5063 |
| net_win_rate | 0.3563 |
| gross_profit_factor | 0.8992 |
| gross_win_rate | 0.3641 |
| sharpe_ratio | -14.8155 |
| sortino_ratio | -9.0630 |
| max_drawdown | 0.9982 |
| cagr | -0.9896 |
| net_avg_win | 27.8878 |
| net_avg_loss | -30.4909 |
| avg_hold_time_bars | 2.7184 |
| exposure | 0.2333 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
