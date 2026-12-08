# EMA Hourly Continuation — GRASS/USDT P55_89

**Symbol:** GRASS/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 414 |
| net_profit_factor | 0.5872 |
| net_win_rate | 0.4807 |
| gross_profit_factor | 0.9967 |
| gross_win_rate | 0.4903 |
| sharpe_ratio | -4.6785 |
| sortino_ratio | -1.8218 |
| max_drawdown | 0.7002 |
| cagr | -0.5795 |
| net_avg_win | 49.6631 |
| net_avg_loss | -78.2814 |
| avg_hold_time_bars | 4.1763 |
| exposure | 0.1441 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
