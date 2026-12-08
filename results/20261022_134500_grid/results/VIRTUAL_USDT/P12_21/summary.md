# EMA Hourly Continuation — VIRTUAL/USDT P12_21

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 820 |
| net_profit_factor | 0.3072 |
| net_win_rate | 0.4134 |
| gross_profit_factor | 0.7017 |
| gross_win_rate | 0.4317 |
| sharpe_ratio | -12.5361 |
| sortino_ratio | -6.8492 |
| max_drawdown | 0.9922 |
| cagr | -0.9702 |
| net_avg_win | 12.9778 |
| net_avg_loss | -29.7739 |
| avg_hold_time_bars | 2.2671 |
| exposure | 0.1536 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
