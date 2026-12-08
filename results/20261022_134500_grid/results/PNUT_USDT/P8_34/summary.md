# EMA Hourly Continuation — PNUT/USDT P8_34

**Symbol:** PNUT/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 718 |
| net_profit_factor | 0.4785 |
| net_win_rate | 0.4345 |
| gross_profit_factor | 0.8403 |
| gross_win_rate | 0.4485 |
| sharpe_ratio | -9.0405 |
| sortino_ratio | -4.5921 |
| max_drawdown | 0.9594 |
| cagr | -0.8967 |
| net_avg_win | 28.1333 |
| net_avg_loss | -45.1783 |
| avg_hold_time_bars | 6.5474 |
| exposure | 0.3885 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
