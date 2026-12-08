# EMA Hourly Continuation — VIRTUAL/USDT P20_144

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 265 |
| net_profit_factor | 0.6738 |
| net_win_rate | 0.4906 |
| gross_profit_factor | 0.9681 |
| gross_win_rate | 0.4981 |
| sharpe_ratio | -2.4958 |
| sortino_ratio | -0.7749 |
| max_drawdown | 0.4479 |
| cagr | -0.3058 |
| net_avg_win | 62.9170 |
| net_avg_loss | -89.9143 |
| avg_hold_time_bars | 23.7245 |
| exposure | 0.5196 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
