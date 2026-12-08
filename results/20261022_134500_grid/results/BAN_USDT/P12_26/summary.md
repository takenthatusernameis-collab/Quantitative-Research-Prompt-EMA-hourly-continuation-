# EMA Hourly Continuation — BAN/USDT P12_26

**Symbol:** BAN/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 726 |
| net_profit_factor | 0.3632 |
| net_win_rate | 0.3788 |
| gross_profit_factor | 0.7569 |
| gross_win_rate | 0.4270 |
| sharpe_ratio | -12.2724 |
| sortino_ratio | -6.3409 |
| max_drawdown | 0.9877 |
| cagr | -0.9594 |
| net_avg_win | 20.4858 |
| net_avg_loss | -34.3886 |
| avg_hold_time_bars | 3.8554 |
| exposure | 0.2333 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
