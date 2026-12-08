# EMA Hourly Continuation — GAS/USDT P8_26

**Symbol:** GAS/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 789 |
| net_profit_factor | 0.3490 |
| net_win_rate | 0.3904 |
| gross_profit_factor | 0.8236 |
| gross_win_rate | 0.4233 |
| sharpe_ratio | -13.0510 |
| sortino_ratio | -7.0458 |
| max_drawdown | 0.9928 |
| cagr | -0.9721 |
| net_avg_win | 17.2804 |
| net_avg_loss | -31.7010 |
| avg_hold_time_bars | 4.9645 |
| exposure | 0.3264 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
