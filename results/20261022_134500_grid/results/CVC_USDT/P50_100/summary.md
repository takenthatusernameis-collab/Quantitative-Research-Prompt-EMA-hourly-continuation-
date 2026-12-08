# EMA Hourly Continuation — CVC/USDT P50_100

**Symbol:** CVC/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 274 |
| net_profit_factor | 0.5594 |
| net_win_rate | 0.4891 |
| gross_profit_factor | 1.0182 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -4.1526 |
| sortino_ratio | -1.3175 |
| max_drawdown | 0.6007 |
| cagr | -0.4709 |
| net_avg_win | 55.1402 |
| net_avg_loss | -94.3406 |
| avg_hold_time_bars | 9.1314 |
| exposure | 0.2085 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
