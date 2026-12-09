# EMA Hourly Continuation — ZEUS/USDT P8_55

**Symbol:** ZEUS/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 810 |
| net_profit_factor | 0.5714 |
| net_win_rate | 0.3765 |
| gross_profit_factor | 0.8231 |
| gross_win_rate | 0.3778 |
| sharpe_ratio | -10.5401 |
| sortino_ratio | -5.6738 |
| max_drawdown | 0.9786 |
| cagr | -0.9370 |
| net_avg_win | 42.7141 |
| net_avg_loss | -45.1512 |
| avg_hold_time_bars | 7.2926 |
| exposure | 0.4923 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
