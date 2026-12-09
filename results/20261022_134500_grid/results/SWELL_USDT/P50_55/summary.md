# EMA Hourly Continuation — SWELL/USDT P50_55

**Symbol:** SWELL/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 442 |
| net_profit_factor | 0.2040 |
| net_win_rate | 0.3258 |
| gross_profit_factor | 0.6372 |
| gross_win_rate | 0.3801 |
| sharpe_ratio | -12.3596 |
| sortino_ratio | -5.0788 |
| max_drawdown | 0.9782 |
| cagr | -0.9362 |
| net_avg_win | 17.3861 |
| net_avg_loss | -41.1847 |
| avg_hold_time_bars | 5.5633 |
| exposure | 0.2049 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
