# EMA Hourly Continuation — LRC/USDT P20_50

**Symbol:** LRC/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 675 |
| net_profit_factor | 0.4246 |
| net_win_rate | 0.3719 |
| gross_profit_factor | 0.8320 |
| gross_win_rate | 0.3881 |
| sharpe_ratio | -11.8350 |
| sortino_ratio | -5.8954 |
| max_drawdown | 0.9833 |
| cagr | -0.9478 |
| net_avg_win | 28.8841 |
| net_avg_loss | -40.2702 |
| avg_hold_time_bars | 4.3200 |
| exposure | 0.2430 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
