# EMA Hourly Continuation — OVR/USDT P8_200

**Symbol:** OVR/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 126 |
| net_profit_factor | 0.5131 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.7320 |
| gross_win_rate | 0.4365 |
| sharpe_ratio | -2.8855 |
| sortino_ratio | -0.6132 |
| max_drawdown | 0.4002 |
| cagr | -0.2561 |
| net_avg_win | 65.0327 |
| net_avg_loss | -95.0503 |
| avg_hold_time_bars | 78.1349 |
| exposure | 0.8204 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
