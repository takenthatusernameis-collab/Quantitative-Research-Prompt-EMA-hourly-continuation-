# EMA Hourly Continuation — ALICE/USDT P26_34

**Symbol:** ALICE/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 601 |
| net_profit_factor | 0.3024 |
| net_win_rate | 0.3661 |
| gross_profit_factor | 0.8432 |
| gross_win_rate | 0.4309 |
| sharpe_ratio | -12.8020 |
| sortino_ratio | -6.1668 |
| max_drawdown | 0.9869 |
| cagr | -0.9574 |
| net_avg_win | 19.4439 |
| net_avg_loss | -37.1266 |
| avg_hold_time_bars | 2.2879 |
| exposure | 0.1146 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
