# EMA Hourly Continuation — PORTAL/USDT P20_26

**Symbol:** PORTAL/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 703 |
| net_profit_factor | 0.2807 |
| net_win_rate | 0.4011 |
| gross_profit_factor | 0.7564 |
| gross_win_rate | 0.4410 |
| sharpe_ratio | -12.5133 |
| sortino_ratio | -6.4189 |
| max_drawdown | 0.9895 |
| cagr | -0.9631 |
| net_avg_win | 13.6870 |
| net_avg_loss | -32.6619 |
| avg_hold_time_bars | 2.3670 |
| exposure | 0.1387 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
