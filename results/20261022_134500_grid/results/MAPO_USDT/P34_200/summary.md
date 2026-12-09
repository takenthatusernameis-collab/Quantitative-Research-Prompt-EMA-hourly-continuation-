# EMA Hourly Continuation — MAPO/USDT P34_200

**Symbol:** MAPO/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 189 |
| net_profit_factor | 0.4434 |
| net_win_rate | 0.4074 |
| gross_profit_factor | 0.7225 |
| gross_win_rate | 0.4180 |
| sharpe_ratio | -4.4754 |
| sortino_ratio | -1.1673 |
| max_drawdown | 0.5629 |
| cagr | -0.4296 |
| net_avg_win | 55.5095 |
| net_avg_loss | -86.0673 |
| avg_hold_time_bars | 31.2381 |
| exposure | 0.4920 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
