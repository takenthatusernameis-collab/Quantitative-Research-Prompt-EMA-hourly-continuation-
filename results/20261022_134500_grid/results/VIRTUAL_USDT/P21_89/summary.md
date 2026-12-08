# EMA Hourly Continuation — VIRTUAL/USDT P21_89

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 392 |
| net_profit_factor | 0.6895 |
| net_win_rate | 0.4974 |
| gross_profit_factor | 1.0089 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -3.1488 |
| sortino_ratio | -1.1898 |
| max_drawdown | 0.5710 |
| cagr | -0.4309 |
| net_avg_win | 61.6014 |
| net_avg_loss | -88.4322 |
| avg_hold_time_bars | 10.6786 |
| exposure | 0.3460 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
