# EMA Hourly Continuation — GAS/USDT P12_26

**Symbol:** GAS/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 741 |
| net_profit_factor | 0.2490 |
| net_win_rate | 0.3819 |
| gross_profit_factor | 0.6877 |
| gross_win_rate | 0.4251 |
| sharpe_ratio | -13.4329 |
| sortino_ratio | -7.0794 |
| max_drawdown | 0.9927 |
| cagr | -0.9723 |
| net_avg_win | 11.6321 |
| net_avg_loss | -28.8612 |
| avg_hold_time_bars | 4.0796 |
| exposure | 0.2519 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
