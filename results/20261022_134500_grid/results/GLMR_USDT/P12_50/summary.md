# EMA Hourly Continuation — GLMR/USDT P12_50

**Symbol:** GLMR/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 676 |
| net_profit_factor | 0.4183 |
| net_win_rate | 0.4009 |
| gross_profit_factor | 0.7566 |
| gross_win_rate | 0.4172 |
| sharpe_ratio | -9.4427 |
| sortino_ratio | -4.6648 |
| max_drawdown | 0.9581 |
| cagr | -0.8974 |
| net_avg_win | 25.3632 |
| net_avg_loss | -40.5712 |
| avg_hold_time_bars | 6.4379 |
| exposure | 0.3627 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
