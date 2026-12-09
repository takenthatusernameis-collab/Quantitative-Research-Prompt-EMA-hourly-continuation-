# EMA Hourly Continuation — KRL/USDT P144_200

**Symbol:** KRL/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 108 |
| net_profit_factor | 0.1784 |
| net_win_rate | 0.3796 |
| gross_profit_factor | 0.7345 |
| gross_win_rate | 0.4352 |
| sharpe_ratio | -6.2567 |
| sortino_ratio | -1.3017 |
| max_drawdown | 0.6459 |
| cagr | -0.5231 |
| net_avg_win | 33.7628 |
| net_avg_loss | -115.7861 |
| avg_hold_time_bars | 14.6852 |
| exposure | 0.1322 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
