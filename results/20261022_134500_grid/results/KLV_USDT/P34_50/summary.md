# EMA Hourly Continuation — KLV/USDT P34_50

**Symbol:** KLV/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 449 |
| net_profit_factor | 0.1863 |
| net_win_rate | 0.3385 |
| gross_profit_factor | 0.5504 |
| gross_win_rate | 0.3719 |
| sharpe_ratio | -12.6984 |
| sortino_ratio | -5.3238 |
| max_drawdown | 0.9824 |
| cagr | -0.9470 |
| net_avg_win | 14.7896 |
| net_avg_loss | -40.6363 |
| avg_hold_time_bars | 3.6971 |
| exposure | 0.1383 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
