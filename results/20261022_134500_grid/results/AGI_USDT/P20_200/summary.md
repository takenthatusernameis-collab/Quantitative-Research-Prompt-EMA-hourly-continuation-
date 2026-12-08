# EMA Hourly Continuation — AGI/USDT P20_200

**Symbol:** AGI/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 196 |
| net_profit_factor | 0.7502 |
| net_win_rate | 0.4898 |
| gross_profit_factor | 0.9785 |
| gross_win_rate | 0.4949 |
| sharpe_ratio | -1.6074 |
| sortino_ratio | -0.4349 |
| max_drawdown | 0.2471 |
| cagr | -0.1814 |
| net_avg_win | 75.0474 |
| net_avg_loss | -96.0315 |
| avg_hold_time_bars | 39.0663 |
| exposure | 0.6381 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
