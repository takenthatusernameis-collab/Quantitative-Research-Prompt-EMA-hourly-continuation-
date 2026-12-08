# EMA Hourly Continuation — CVC/USDT P34_200

**Symbol:** CVC/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 183 |
| net_profit_factor | 0.6585 |
| net_win_rate | 0.4863 |
| gross_profit_factor | 0.9139 |
| gross_win_rate | 0.4863 |
| sharpe_ratio | -2.2606 |
| sortino_ratio | -0.5875 |
| max_drawdown | 0.3415 |
| cagr | -0.2415 |
| net_avg_win | 68.2901 |
| net_avg_loss | -98.1899 |
| avg_hold_time_bars | 33.9727 |
| exposure | 0.5181 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
