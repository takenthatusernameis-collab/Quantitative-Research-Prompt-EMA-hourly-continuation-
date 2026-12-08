# EMA Hourly Continuation — ORDER/USDT P55_200

**Symbol:** ORDER/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 195 |
| net_profit_factor | 0.7213 |
| net_win_rate | 0.4923 |
| gross_profit_factor | 0.9835 |
| gross_win_rate | 0.4974 |
| sharpe_ratio | -1.8750 |
| sortino_ratio | -0.5034 |
| max_drawdown | 0.2894 |
| cagr | -0.2102 |
| net_avg_win | 74.4743 |
| net_avg_loss | -100.1219 |
| avg_hold_time_bars | 25.5795 |
| exposure | 0.4157 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
