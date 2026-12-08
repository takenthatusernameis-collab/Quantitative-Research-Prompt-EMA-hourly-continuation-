# EMA Hourly Continuation — CVC/USDT P8_12

**Symbol:** CVC/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 641 |
| net_profit_factor | 0.2894 |
| net_win_rate | 0.4072 |
| gross_profit_factor | 0.8745 |
| gross_win_rate | 0.4509 |
| sharpe_ratio | -12.5433 |
| sortino_ratio | -6.1748 |
| max_drawdown | 0.9886 |
| cagr | -0.9610 |
| net_avg_win | 15.4191 |
| net_avg_loss | -36.5971 |
| avg_hold_time_bars | 4.4805 |
| exposure | 0.2393 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
