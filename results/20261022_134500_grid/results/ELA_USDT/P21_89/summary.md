# EMA Hourly Continuation — ELA/USDT P21_89

**Symbol:** ELA/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 495 |
| net_profit_factor | 0.4488 |
| net_win_rate | 0.4182 |
| gross_profit_factor | 0.7438 |
| gross_win_rate | 0.4303 |
| sharpe_ratio | -6.8045 |
| sortino_ratio | -2.8812 |
| max_drawdown | 0.8538 |
| cagr | -0.7479 |
| net_avg_win | 33.3724 |
| net_avg_loss | -53.4500 |
| avg_hold_time_bars | 8.5939 |
| exposure | 0.3545 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
