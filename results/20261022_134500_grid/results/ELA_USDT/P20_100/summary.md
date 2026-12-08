# EMA Hourly Continuation — ELA/USDT P20_100

**Symbol:** ELA/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 459 |
| net_profit_factor | 0.3844 |
| net_win_rate | 0.3965 |
| gross_profit_factor | 0.6165 |
| gross_win_rate | 0.3987 |
| sharpe_ratio | -7.4155 |
| sortino_ratio | -3.0074 |
| max_drawdown | 0.8687 |
| cagr | -0.7699 |
| net_avg_win | 29.7250 |
| net_avg_loss | -50.8066 |
| avg_hold_time_bars | 10.7887 |
| exposure | 0.4127 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
