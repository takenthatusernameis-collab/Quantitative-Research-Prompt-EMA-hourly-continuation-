# EMA Hourly Continuation — VIRTUAL/USDT P26_89

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 387 |
| net_profit_factor | 0.5742 |
| net_win_rate | 0.4599 |
| gross_profit_factor | 0.8337 |
| gross_win_rate | 0.4599 |
| sharpe_ratio | -4.4906 |
| sortino_ratio | -1.6811 |
| max_drawdown | 0.6822 |
| cagr | -0.5510 |
| net_avg_win | 50.6952 |
| net_avg_loss | -75.1887 |
| avg_hold_time_bars | 9.5245 |
| exposure | 0.3047 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
