# EMA Hourly Continuation — PRCL/USDT P20_26

**Symbol:** PRCL/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 701 |
| net_profit_factor | 0.3177 |
| net_win_rate | 0.3581 |
| gross_profit_factor | 0.7203 |
| gross_win_rate | 0.4023 |
| sharpe_ratio | -13.5782 |
| sortino_ratio | -6.9712 |
| max_drawdown | 0.9927 |
| cagr | -0.9715 |
| net_avg_win | 18.4131 |
| net_avg_loss | -32.3291 |
| avg_hold_time_bars | 2.2111 |
| exposure | 0.1281 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
