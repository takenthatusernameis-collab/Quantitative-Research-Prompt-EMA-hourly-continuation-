# EMA Hourly Continuation — COQ/USDT P144_200

**Symbol:** COQ/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 260 |
| net_profit_factor | 0.3530 |
| net_win_rate | 0.3346 |
| gross_profit_factor | 0.5212 |
| gross_win_rate | 0.3346 |
| sharpe_ratio | -7.1206 |
| sortino_ratio | -2.2022 |
| max_drawdown | 0.7726 |
| cagr | -0.6585 |
| net_avg_win | 48.3231 |
| net_avg_loss | -68.8339 |
| avg_hold_time_bars | 4.0000 |
| exposure | 0.0867 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
