# EMA Hourly Continuation — ELA/USDT P144_200

**Symbol:** ELA/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 262 |
| net_profit_factor | 0.4569 |
| net_win_rate | 0.4275 |
| gross_profit_factor | 0.7940 |
| gross_win_rate | 0.4313 |
| sharpe_ratio | -5.3498 |
| sortino_ratio | -1.6633 |
| max_drawdown | 0.6721 |
| cagr | -0.5495 |
| net_avg_win | 49.9117 |
| net_avg_loss | -81.5678 |
| avg_hold_time_bars | 5.6031 |
| exposure | 0.1223 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
