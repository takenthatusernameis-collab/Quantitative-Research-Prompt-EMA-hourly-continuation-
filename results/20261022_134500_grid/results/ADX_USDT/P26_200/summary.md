# EMA Hourly Continuation — ADX/USDT P26_200

**Symbol:** ADX/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 198 |
| net_profit_factor | 0.6503 |
| net_win_rate | 0.5202 |
| gross_profit_factor | 1.0840 |
| gross_win_rate | 0.5202 |
| sharpe_ratio | -2.4983 |
| sortino_ratio | -0.6575 |
| max_drawdown | 0.4283 |
| cagr | -0.2857 |
| net_avg_win | 66.6887 |
| net_avg_loss | -111.1781 |
| avg_hold_time_bars | 32.0202 |
| exposure | 0.5283 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
