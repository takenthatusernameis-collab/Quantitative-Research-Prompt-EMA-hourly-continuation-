# EMA Hourly Continuation — GAS/USDT P26_144

**Symbol:** GAS/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 267 |
| net_profit_factor | 0.5702 |
| net_win_rate | 0.4607 |
| gross_profit_factor | 0.9068 |
| gross_win_rate | 0.4757 |
| sharpe_ratio | -3.8887 |
| sortino_ratio | -1.2112 |
| max_drawdown | 0.5679 |
| cagr | -0.4391 |
| net_avg_win | 59.0002 |
| net_avg_loss | -88.3873 |
| avg_hold_time_bars | 21.7603 |
| exposure | 0.4842 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
