# EMA Hourly Continuation — KRL/USDT P8_12

**Symbol:** KRL/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 472 |
| net_profit_factor | 0.0924 |
| net_win_rate | 0.1780 |
| gross_profit_factor | 0.6373 |
| gross_win_rate | 0.4195 |
| sharpe_ratio | -18.3435 |
| sortino_ratio | -9.1203 |
| max_drawdown | 0.9990 |
| cagr | -0.9937 |
| net_avg_win | 12.1034 |
| net_avg_loss | -28.3687 |
| avg_hold_time_bars | 7.6737 |
| exposure | 0.3018 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
