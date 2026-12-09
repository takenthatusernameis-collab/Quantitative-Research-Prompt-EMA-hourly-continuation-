# EMA Hourly Continuation — SD/USDT P21_50

**Symbol:** SD/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 520 |
| net_profit_factor | 0.3495 |
| net_win_rate | 0.3635 |
| gross_profit_factor | 0.6400 |
| gross_win_rate | 0.3769 |
| sharpe_ratio | -10.1619 |
| sortino_ratio | -4.4385 |
| max_drawdown | 0.9541 |
| cagr | -0.8896 |
| net_avg_win | 27.0704 |
| net_avg_loss | -44.2276 |
| avg_hold_time_bars | 5.4096 |
| exposure | 0.2325 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
