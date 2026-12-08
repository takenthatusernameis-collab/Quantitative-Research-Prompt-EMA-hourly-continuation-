# EMA Hourly Continuation — ORDER/USDT P26_50

**Symbol:** ORDER/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 487 |
| net_profit_factor | 0.4567 |
| net_win_rate | 0.4374 |
| gross_profit_factor | 0.8226 |
| gross_win_rate | 0.4579 |
| sharpe_ratio | -7.3884 |
| sortino_ratio | -3.1209 |
| max_drawdown | 0.8786 |
| cagr | -0.7809 |
| net_avg_win | 34.5352 |
| net_avg_loss | -58.7809 |
| avg_hold_time_bars | 4.2936 |
| exposure | 0.1742 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
