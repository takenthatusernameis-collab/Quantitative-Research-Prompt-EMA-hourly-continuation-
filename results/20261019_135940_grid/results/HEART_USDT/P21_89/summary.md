# EMA Hourly Continuation — HEART/USDT P21_89

**Symbol:** HEART/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 576 |
| net_profit_factor | 0.5521 |
| net_win_rate | 0.4549 |
| gross_profit_factor | 0.8216 |
| gross_win_rate | 0.4549 |
| sharpe_ratio | -4.3931 |
| sortino_ratio | -1.4686 |
| max_drawdown | 0.8531 |
| cagr | -0.5180 |
| net_avg_win | 39.5210 |
| net_avg_loss | -59.7280 |
| avg_hold_time_bars | 13.3663 |
| exposure | 0.3500 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
