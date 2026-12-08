# EMA Hourly Continuation — BAN/USDT P100_200

**Symbol:** BAN/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 301 |
| net_profit_factor | 0.4316 |
| net_win_rate | 0.3987 |
| gross_profit_factor | 0.7610 |
| gross_win_rate | 0.4219 |
| sharpe_ratio | -6.9193 |
| sortino_ratio | -2.2876 |
| max_drawdown | 0.8128 |
| cagr | -0.6849 |
| net_avg_win | 50.2579 |
| net_avg_loss | -77.2086 |
| avg_hold_time_bars | 6.9169 |
| exposure | 0.1735 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
