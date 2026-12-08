# EMA Hourly Continuation — PNUT/USDT P55_89

**Symbol:** PNUT/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 427 |
| net_profit_factor | 0.4599 |
| net_win_rate | 0.4098 |
| gross_profit_factor | 0.8368 |
| gross_win_rate | 0.4262 |
| sharpe_ratio | -7.7570 |
| sortino_ratio | -3.0594 |
| max_drawdown | 0.8738 |
| cagr | -0.7766 |
| net_avg_win | 42.5094 |
| net_avg_loss | -64.1953 |
| avg_hold_time_bars | 4.4871 |
| exposure | 0.1584 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
