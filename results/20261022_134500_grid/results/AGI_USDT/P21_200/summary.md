# EMA Hourly Continuation — AGI/USDT P21_200

**Symbol:** AGI/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 188 |
| net_profit_factor | 0.7542 |
| net_win_rate | 0.4894 |
| gross_profit_factor | 0.9955 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -1.5178 |
| sortino_ratio | -0.4024 |
| max_drawdown | 0.2417 |
| cagr | -0.1689 |
| net_avg_win | 74.6514 |
| net_avg_loss | -94.8596 |
| avg_hold_time_bars | 41.8883 |
| exposure | 0.6562 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
