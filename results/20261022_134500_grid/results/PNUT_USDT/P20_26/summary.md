# EMA Hourly Continuation — PNUT/USDT P20_26

**Symbol:** PNUT/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 676 |
| net_profit_factor | 0.3022 |
| net_win_rate | 0.3713 |
| gross_profit_factor | 0.8472 |
| gross_win_rate | 0.4231 |
| sharpe_ratio | -13.7322 |
| sortino_ratio | -6.9384 |
| max_drawdown | 0.9935 |
| cagr | -0.9737 |
| net_avg_win | 17.1423 |
| net_avg_loss | -33.4987 |
| avg_hold_time_bars | 2.3979 |
| exposure | 0.1340 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
