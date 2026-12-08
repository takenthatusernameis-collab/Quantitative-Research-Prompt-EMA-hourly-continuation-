# EMA Hourly Continuation — ORDER/USDT P12_100

**Symbol:** ORDER/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 375 |
| net_profit_factor | 0.6248 |
| net_win_rate | 0.4667 |
| gross_profit_factor | 0.8931 |
| gross_win_rate | 0.4720 |
| sharpe_ratio | -3.8401 |
| sortino_ratio | -1.4180 |
| max_drawdown | 0.6062 |
| cagr | -0.4893 |
| net_avg_win | 57.2532 |
| net_avg_loss | -80.1799 |
| avg_hold_time_bars | 16.8827 |
| exposure | 0.5276 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
