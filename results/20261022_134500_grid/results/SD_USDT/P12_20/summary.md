# EMA Hourly Continuation — SD/USDT P12_20

**Symbol:** SD/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 746 |
| net_profit_factor | 0.2505 |
| net_win_rate | 0.3445 |
| gross_profit_factor | 0.5917 |
| gross_win_rate | 0.3834 |
| sharpe_ratio | -14.2560 |
| sortino_ratio | -7.4562 |
| max_drawdown | 0.9952 |
| cagr | -0.9790 |
| net_avg_win | 12.9416 |
| net_avg_loss | -27.1531 |
| avg_hold_time_bars | 3.2936 |
| exposure | 0.2031 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
