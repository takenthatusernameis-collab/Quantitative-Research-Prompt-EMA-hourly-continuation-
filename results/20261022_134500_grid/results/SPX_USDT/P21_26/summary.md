# EMA Hourly Continuation — SPX/USDT P21_26

**Symbol:** SPX/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 687 |
| net_profit_factor | 0.2821 |
| net_win_rate | 0.3523 |
| gross_profit_factor | 0.5937 |
| gross_win_rate | 0.3872 |
| sharpe_ratio | -13.8848 |
| sortino_ratio | -7.0530 |
| max_drawdown | 0.9940 |
| cagr | -0.9751 |
| net_avg_win | 16.1353 |
| net_avg_loss | -31.1094 |
| avg_hold_time_bars | 1.8646 |
| exposure | 0.1059 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
