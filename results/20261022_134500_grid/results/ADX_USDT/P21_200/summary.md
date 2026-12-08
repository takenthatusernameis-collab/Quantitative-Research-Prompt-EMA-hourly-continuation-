# EMA Hourly Continuation — ADX/USDT P21_200

**Symbol:** ADX/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 214 |
| net_profit_factor | 0.6489 |
| net_win_rate | 0.5187 |
| gross_profit_factor | 1.0565 |
| gross_win_rate | 0.5187 |
| sharpe_ratio | -2.5609 |
| sortino_ratio | -0.6993 |
| max_drawdown | 0.4530 |
| cagr | -0.3008 |
| net_avg_win | 64.5022 |
| net_avg_loss | -107.1284 |
| avg_hold_time_bars | 30.8084 |
| exposure | 0.5494 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
