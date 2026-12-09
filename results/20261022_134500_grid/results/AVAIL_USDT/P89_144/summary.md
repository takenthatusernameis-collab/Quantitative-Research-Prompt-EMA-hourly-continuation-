# EMA Hourly Continuation — AVAIL/USDT P89_144

**Symbol:** AVAIL/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 223 |
| net_profit_factor | 0.3050 |
| net_win_rate | 0.3722 |
| gross_profit_factor | 0.5459 |
| gross_win_rate | 0.3812 |
| sharpe_ratio | -6.3950 |
| sortino_ratio | -1.8391 |
| max_drawdown | 0.7204 |
| cagr | -0.5940 |
| net_avg_win | 37.4888 |
| net_avg_loss | -72.8732 |
| avg_hold_time_bars | 9.7309 |
| exposure | 0.1808 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
