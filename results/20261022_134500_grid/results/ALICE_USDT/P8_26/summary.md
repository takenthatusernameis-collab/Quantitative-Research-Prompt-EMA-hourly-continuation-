# EMA Hourly Continuation — ALICE/USDT P8_26

**Symbol:** ALICE/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 825 |
| net_profit_factor | 0.4548 |
| net_win_rate | 0.4412 |
| gross_profit_factor | 0.8399 |
| gross_win_rate | 0.4606 |
| sharpe_ratio | -9.5244 |
| sortino_ratio | -5.2212 |
| max_drawdown | 0.9720 |
| cagr | -0.9229 |
| net_avg_win | 22.2339 |
| net_avg_loss | -38.5990 |
| avg_hold_time_bars | 4.2994 |
| exposure | 0.2956 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
