# EMA Hourly Continuation — PNUT/USDT P8_12

**Symbol:** PNUT/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 999 |
| net_profit_factor | 0.2422 |
| net_win_rate | 0.3433 |
| gross_profit_factor | 0.6647 |
| gross_win_rate | 0.3934 |
| sharpe_ratio | -18.3688 |
| sortino_ratio | -11.3556 |
| max_drawdown | 0.9997 |
| cagr | -0.9974 |
| net_avg_win | 9.3177 |
| net_avg_loss | -20.1118 |
| avg_hold_time_bars | 2.0110 |
| exposure | 0.1660 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
