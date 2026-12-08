# EMA Hourly Continuation — LYX/USDT P50_200

**Symbol:** LYX/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 265 |
| net_profit_factor | 0.5753 |
| net_win_rate | 0.4302 |
| gross_profit_factor | 0.7413 |
| gross_win_rate | 0.4340 |
| sharpe_ratio | -3.6102 |
| sortino_ratio | -1.1239 |
| max_drawdown | 0.5248 |
| cagr | -0.4102 |
| net_avg_win | 61.1791 |
| net_avg_loss | -80.2827 |
| avg_hold_time_bars | 16.6075 |
| exposure | 0.3668 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
