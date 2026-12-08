# EMA Hourly Continuation — NATIX/USDT P26_144

**Symbol:** NATIX/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 275 |
| net_profit_factor | 0.5004 |
| net_win_rate | 0.4000 |
| gross_profit_factor | 0.6746 |
| gross_win_rate | 0.4000 |
| sharpe_ratio | -4.7125 |
| sortino_ratio | -1.4791 |
| max_drawdown | 0.6621 |
| cagr | -0.5063 |
| net_avg_win | 56.4174 |
| net_avg_loss | -75.1678 |
| avg_hold_time_bars | 18.7891 |
| exposure | 0.4306 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
