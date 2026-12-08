# EMA Hourly Continuation — VIRTUAL/USDT P20_21

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 683 |
| net_profit_factor | 0.1319 |
| net_win_rate | 0.2972 |
| gross_profit_factor | 0.5215 |
| gross_win_rate | 0.3763 |
| sharpe_ratio | -17.8952 |
| sortino_ratio | -9.5322 |
| max_drawdown | 0.9994 |
| cagr | -0.9952 |
| net_avg_win | 7.4801 |
| net_avg_loss | -23.9837 |
| avg_hold_time_bars | 1.5373 |
| exposure | 0.0868 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
