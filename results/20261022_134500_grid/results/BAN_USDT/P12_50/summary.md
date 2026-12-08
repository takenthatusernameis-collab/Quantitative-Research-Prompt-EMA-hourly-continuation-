# EMA Hourly Continuation — BAN/USDT P12_50

**Symbol:** BAN/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 559 |
| net_profit_factor | 0.4050 |
| net_win_rate | 0.3900 |
| gross_profit_factor | 0.6796 |
| gross_win_rate | 0.4150 |
| sharpe_ratio | -9.0733 |
| sortino_ratio | -4.0855 |
| max_drawdown | 0.9369 |
| cagr | -0.8639 |
| net_avg_win | 29.1866 |
| net_avg_loss | -46.0747 |
| avg_hold_time_bars | 8.1360 |
| exposure | 0.3790 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
