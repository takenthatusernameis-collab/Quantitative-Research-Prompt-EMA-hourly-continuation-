# EMA Hourly Continuation — VIRTUAL/USDT P26_50

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 541 |
| net_profit_factor | 0.3762 |
| net_win_rate | 0.4159 |
| gross_profit_factor | 0.7060 |
| gross_win_rate | 0.4307 |
| sharpe_ratio | -8.6087 |
| sortino_ratio | -3.8240 |
| max_drawdown | 0.9268 |
| cagr | -0.8494 |
| net_avg_win | 24.8397 |
| net_avg_loss | -47.0152 |
| avg_hold_time_bars | 3.4547 |
| exposure | 0.1545 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
