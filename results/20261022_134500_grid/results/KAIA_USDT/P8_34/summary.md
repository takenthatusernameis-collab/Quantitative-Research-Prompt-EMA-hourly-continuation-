# EMA Hourly Continuation — KAIA/USDT P8_34

**Symbol:** KAIA/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 723 |
| net_profit_factor | 0.3826 |
| net_win_rate | 0.4371 |
| gross_profit_factor | 0.9107 |
| gross_win_rate | 0.4661 |
| sharpe_ratio | -10.1202 |
| sortino_ratio | -5.1778 |
| max_drawdown | 0.9746 |
| cagr | -0.9268 |
| net_avg_win | 19.0779 |
| net_avg_loss | -38.7179 |
| avg_hold_time_bars | 6.2061 |
| exposure | 0.3709 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
