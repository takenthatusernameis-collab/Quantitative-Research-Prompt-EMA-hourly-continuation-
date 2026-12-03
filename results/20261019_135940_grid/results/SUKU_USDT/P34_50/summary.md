# EMA Hourly Continuation — SUKU/USDT P34_50

**Symbol:** SUKU/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 773 |
| net_profit_factor | 0.3158 |
| net_win_rate | 0.3726 |
| gross_profit_factor | 0.7888 |
| gross_win_rate | 0.4049 |
| sharpe_ratio | -9.8128 |
| sortino_ratio | -3.8905 |
| max_drawdown | 0.9933 |
| cagr | -0.8623 |
| net_avg_win | 15.9149 |
| net_avg_loss | -29.9271 |
| avg_hold_time_bars | 4.2781 |
| exposure | 0.1503 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
