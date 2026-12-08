# EMA Hourly Continuation — LRC/USDT P34_55

**Symbol:** LRC/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 610 |
| net_profit_factor | 0.3646 |
| net_win_rate | 0.3754 |
| gross_profit_factor | 0.8374 |
| gross_win_rate | 0.4000 |
| sharpe_ratio | -11.8870 |
| sortino_ratio | -5.6952 |
| max_drawdown | 0.9804 |
| cagr | -0.9427 |
| net_avg_win | 24.5573 |
| net_avg_loss | -40.4845 |
| avg_hold_time_bars | 3.2934 |
| exposure | 0.1674 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
