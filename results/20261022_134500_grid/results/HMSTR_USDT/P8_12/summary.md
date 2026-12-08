# EMA Hourly Continuation — HMSTR/USDT P8_12

**Symbol:** HMSTR/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1056 |
| net_profit_factor | 0.1852 |
| net_win_rate | 0.3182 |
| gross_profit_factor | 0.6229 |
| gross_win_rate | 0.3693 |
| sharpe_ratio | -20.8772 |
| sortino_ratio | -13.4977 |
| max_drawdown | 1.0000 |
| cagr | -0.9994 |
| net_avg_win | 6.7632 |
| net_avg_loss | -17.0445 |
| avg_hold_time_bars | 1.6780 |
| exposure | 0.1477 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
