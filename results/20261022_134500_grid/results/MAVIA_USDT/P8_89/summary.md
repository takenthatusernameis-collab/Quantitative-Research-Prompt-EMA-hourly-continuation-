# EMA Hourly Continuation — MAVIA/USDT P8_89

**Symbol:** MAVIA/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 420 |
| net_profit_factor | 0.5377 |
| net_win_rate | 0.4357 |
| gross_profit_factor | 0.8149 |
| gross_win_rate | 0.4500 |
| sharpe_ratio | -5.5003 |
| sortino_ratio | -2.1322 |
| max_drawdown | 0.7769 |
| cagr | -0.6489 |
| net_avg_win | 48.4105 |
| net_avg_loss | -69.5140 |
| avg_hold_time_bars | 18.6643 |
| exposure | 0.6532 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
