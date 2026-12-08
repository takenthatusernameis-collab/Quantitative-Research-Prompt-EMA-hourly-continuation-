# EMA Hourly Continuation — HMSTR/USDT P20_50

**Symbol:** HMSTR/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 592 |
| net_profit_factor | 0.3925 |
| net_win_rate | 0.4223 |
| gross_profit_factor | 0.7433 |
| gross_win_rate | 0.4375 |
| sharpe_ratio | -9.1774 |
| sortino_ratio | -4.2560 |
| max_drawdown | 0.9518 |
| cagr | -0.8819 |
| net_avg_win | 24.4606 |
| net_avg_loss | -45.5520 |
| avg_hold_time_bars | 4.6791 |
| exposure | 0.2308 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
