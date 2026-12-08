# EMA Hourly Continuation — AGI/USDT P8_26

**Symbol:** AGI/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 638 |
| net_profit_factor | 0.4978 |
| net_win_rate | 0.4765 |
| gross_profit_factor | 1.0159 |
| gross_win_rate | 0.4859 |
| sharpe_ratio | -6.9918 |
| sortino_ratio | -3.3529 |
| max_drawdown | 0.8930 |
| cagr | -0.8044 |
| net_avg_win | 29.1153 |
| net_avg_loss | -53.2368 |
| avg_hold_time_bars | 6.2853 |
| exposure | 0.3342 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
