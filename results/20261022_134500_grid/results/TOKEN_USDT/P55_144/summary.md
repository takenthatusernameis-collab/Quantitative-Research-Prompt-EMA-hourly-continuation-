# EMA Hourly Continuation — TOKEN/USDT P55_144

**Symbol:** TOKEN/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 288 |
| net_profit_factor | 0.5640 |
| net_win_rate | 0.4653 |
| gross_profit_factor | 0.9368 |
| gross_win_rate | 0.4826 |
| sharpe_ratio | -4.1949 |
| sortino_ratio | -1.3617 |
| max_drawdown | 0.6061 |
| cagr | -0.4819 |
| net_avg_win | 57.3029 |
| net_avg_loss | -88.4124 |
| avg_hold_time_bars | 11.2396 |
| exposure | 0.2697 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
