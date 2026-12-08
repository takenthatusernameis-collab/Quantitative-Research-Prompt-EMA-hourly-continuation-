# EMA Hourly Continuation — KAIA/USDT P12_21

**Symbol:** KAIA/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 796 |
| net_profit_factor | 0.2813 |
| net_win_rate | 0.3995 |
| gross_profit_factor | 0.9496 |
| gross_win_rate | 0.4548 |
| sharpe_ratio | -14.3476 |
| sortino_ratio | -7.8566 |
| max_drawdown | 0.9966 |
| cagr | -0.9838 |
| net_avg_win | 12.2669 |
| net_avg_loss | -29.0106 |
| avg_hold_time_bars | 2.8141 |
| exposure | 0.1851 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
