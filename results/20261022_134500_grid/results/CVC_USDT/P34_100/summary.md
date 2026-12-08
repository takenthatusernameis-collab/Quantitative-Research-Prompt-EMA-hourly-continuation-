# EMA Hourly Continuation — CVC/USDT P34_100

**Symbol:** CVC/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 285 |
| net_profit_factor | 0.4985 |
| net_win_rate | 0.4596 |
| gross_profit_factor | 0.8791 |
| gross_win_rate | 0.4737 |
| sharpe_ratio | -4.6514 |
| sortino_ratio | -1.4899 |
| max_drawdown | 0.6553 |
| cagr | -0.5208 |
| net_avg_win | 48.1830 |
| net_avg_loss | -82.2141 |
| avg_hold_time_bars | 12.1018 |
| exposure | 0.2874 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
