# EMA Hourly Continuation — WELL/USDT P26_50

**Symbol:** WELL/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 430 |
| net_profit_factor | 0.4191 |
| net_win_rate | 0.4326 |
| gross_profit_factor | 0.8447 |
| gross_win_rate | 0.4628 |
| sharpe_ratio | -7.3024 |
| sortino_ratio | -2.9028 |
| max_drawdown | 0.8644 |
| cagr | -0.7624 |
| net_avg_win | 33.3777 |
| net_avg_loss | -60.7045 |
| avg_hold_time_bars | 6.0767 |
| exposure | 0.2177 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
