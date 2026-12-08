# EMA Hourly Continuation — VIRTUAL/USDT P144_200

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 199 |
| net_profit_factor | 0.5638 |
| net_win_rate | 0.4975 |
| gross_profit_factor | 1.0131 |
| gross_win_rate | 0.5075 |
| sharpe_ratio | -3.2638 |
| sortino_ratio | -0.8771 |
| max_drawdown | 0.4927 |
| cagr | -0.3483 |
| net_avg_win | 58.2794 |
| net_avg_loss | -102.3391 |
| avg_hold_time_bars | 3.5678 |
| exposure | 0.0587 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
