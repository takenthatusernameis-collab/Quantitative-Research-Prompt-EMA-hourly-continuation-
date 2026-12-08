# EMA Hourly Continuation — ORDER/USDT P21_34

**Symbol:** ORDER/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 580 |
| net_profit_factor | 0.3459 |
| net_win_rate | 0.4000 |
| gross_profit_factor | 0.6982 |
| gross_win_rate | 0.4362 |
| sharpe_ratio | -10.1705 |
| sortino_ratio | -4.6881 |
| max_drawdown | 0.9604 |
| cagr | -0.9046 |
| net_avg_win | 21.8789 |
| net_avg_loss | -42.1725 |
| avg_hold_time_bars | 3.4241 |
| exposure | 0.1655 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
