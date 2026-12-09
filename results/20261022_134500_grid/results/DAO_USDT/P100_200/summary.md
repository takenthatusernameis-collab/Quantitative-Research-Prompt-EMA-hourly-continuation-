# EMA Hourly Continuation — DAO/USDT P100_200

**Symbol:** DAO/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 298 |
| net_profit_factor | 0.1655 |
| net_win_rate | 0.2584 |
| gross_profit_factor | 0.3249 |
| gross_win_rate | 0.2718 |
| sharpe_ratio | -10.1317 |
| sortino_ratio | -3.4148 |
| max_drawdown | 0.9011 |
| cagr | -0.8149 |
| net_avg_win | 23.2027 |
| net_avg_loss | -48.8451 |
| avg_hold_time_bars | 9.3859 |
| exposure | 0.2331 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
