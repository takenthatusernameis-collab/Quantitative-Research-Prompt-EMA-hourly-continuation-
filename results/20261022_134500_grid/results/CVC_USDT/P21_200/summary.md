# EMA Hourly Continuation — CVC/USDT P21_200

**Symbol:** CVC/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 188 |
| net_profit_factor | 0.7095 |
| net_win_rate | 0.5053 |
| gross_profit_factor | 1.0541 |
| gross_win_rate | 0.5160 |
| sharpe_ratio | -1.8636 |
| sortino_ratio | -0.4900 |
| max_drawdown | 0.3191 |
| cagr | -0.2080 |
| net_avg_win | 70.2932 |
| net_avg_loss | -101.1991 |
| avg_hold_time_bars | 38.7979 |
| exposure | 0.6078 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
