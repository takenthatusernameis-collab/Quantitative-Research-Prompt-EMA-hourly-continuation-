# EMA Hourly Continuation — PNUT/USDT P20_50

**Symbol:** PNUT/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 567 |
| net_profit_factor | 0.5145 |
| net_win_rate | 0.4392 |
| gross_profit_factor | 0.9803 |
| gross_win_rate | 0.4638 |
| sharpe_ratio | -7.5226 |
| sortino_ratio | -3.4257 |
| max_drawdown | 0.8981 |
| cagr | -0.8073 |
| net_avg_win | 38.1739 |
| net_avg_loss | -58.1011 |
| avg_hold_time_bars | 5.1005 |
| exposure | 0.2390 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
