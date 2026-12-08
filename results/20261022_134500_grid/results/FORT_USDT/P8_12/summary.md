# EMA Hourly Continuation — FORT/USDT P8_12

**Symbol:** FORT/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 722 |
| net_profit_factor | 0.2212 |
| net_win_rate | 0.3490 |
| gross_profit_factor | 0.7786 |
| gross_win_rate | 0.4003 |
| sharpe_ratio | -13.8897 |
| sortino_ratio | -7.2078 |
| max_drawdown | 0.9935 |
| cagr | -0.9737 |
| net_avg_win | 11.1977 |
| net_avg_loss | -27.1406 |
| avg_hold_time_bars | 3.8573 |
| exposure | 0.2302 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
