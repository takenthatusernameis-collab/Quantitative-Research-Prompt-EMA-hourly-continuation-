# EMA Hourly Continuation — VIRTUAL/USDT P34_55

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 487 |
| net_profit_factor | 0.3276 |
| net_win_rate | 0.3943 |
| gross_profit_factor | 0.6645 |
| gross_win_rate | 0.4209 |
| sharpe_ratio | -9.2383 |
| sortino_ratio | -3.8828 |
| max_drawdown | 0.9342 |
| cagr | -0.8606 |
| net_avg_win | 23.7025 |
| net_avg_loss | -47.0942 |
| avg_hold_time_bars | 3.0842 |
| exposure | 0.1241 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
