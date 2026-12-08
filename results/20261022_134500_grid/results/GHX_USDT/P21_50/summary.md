# EMA Hourly Continuation — GHX/USDT P21_50

**Symbol:** GHX/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 530 |
| net_profit_factor | 0.2533 |
| net_win_rate | 0.3453 |
| gross_profit_factor | 0.5267 |
| gross_win_rate | 0.3679 |
| sharpe_ratio | -11.6999 |
| sortino_ratio | -5.1905 |
| max_drawdown | 0.9737 |
| cagr | -0.9289 |
| net_avg_win | 18.0380 |
| net_avg_loss | -37.5602 |
| avg_hold_time_bars | 5.0057 |
| exposure | 0.2211 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
