# EMA Hourly Continuation — DYM/USDT P8_50

**Symbol:** DYM/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 514 |
| net_profit_factor | 0.5969 |
| net_win_rate | 0.4747 |
| gross_profit_factor | 0.9381 |
| gross_win_rate | 0.4864 |
| sharpe_ratio | -4.8013 |
| sortino_ratio | -2.0760 |
| max_drawdown | 0.7496 |
| cagr | -0.6285 |
| net_avg_win | 45.0590 |
| net_avg_loss | -68.2152 |
| avg_hold_time_bars | 11.5272 |
| exposure | 0.4938 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
