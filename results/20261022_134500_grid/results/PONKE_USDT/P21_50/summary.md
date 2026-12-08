# EMA Hourly Continuation — PONKE/USDT P21_50

**Symbol:** PONKE/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 663 |
| net_profit_factor | 0.4194 |
| net_win_rate | 0.3665 |
| gross_profit_factor | 0.7523 |
| gross_win_rate | 0.3741 |
| sharpe_ratio | -11.2755 |
| sortino_ratio | -5.5068 |
| max_drawdown | 0.9781 |
| cagr | -0.9357 |
| net_avg_win | 29.0528 |
| net_avg_loss | -40.0800 |
| avg_hold_time_bars | 4.2609 |
| exposure | 0.2335 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
