# EMA Hourly Continuation — AVAIL/USDT P100_144

**Symbol:** AVAIL/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 221 |
| net_profit_factor | 0.2809 |
| net_win_rate | 0.3575 |
| gross_profit_factor | 0.5444 |
| gross_win_rate | 0.3710 |
| sharpe_ratio | -6.9853 |
| sortino_ratio | -2.0009 |
| max_drawdown | 0.7568 |
| cagr | -0.6364 |
| net_avg_win | 37.0756 |
| net_avg_loss | -73.4329 |
| avg_hold_time_bars | 9.3484 |
| exposure | 0.1722 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
