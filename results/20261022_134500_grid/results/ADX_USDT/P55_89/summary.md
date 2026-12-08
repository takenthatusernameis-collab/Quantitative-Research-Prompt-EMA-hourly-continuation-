# EMA Hourly Continuation — ADX/USDT P55_89

**Symbol:** ADX/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 305 |
| net_profit_factor | 0.4773 |
| net_win_rate | 0.4951 |
| gross_profit_factor | 1.1758 |
| gross_win_rate | 0.5279 |
| sharpe_ratio | -5.2878 |
| sortino_ratio | -1.7524 |
| max_drawdown | 0.7068 |
| cagr | -0.5869 |
| net_avg_win | 42.4548 |
| net_avg_loss | -87.2163 |
| avg_hold_time_bars | 4.5607 |
| exposure | 0.1159 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
