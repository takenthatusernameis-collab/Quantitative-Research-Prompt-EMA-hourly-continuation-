# EMA Hourly Continuation — PNUT/USDT P100_144

**Symbol:** PNUT/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 318 |
| net_profit_factor | 0.4141 |
| net_win_rate | 0.4088 |
| gross_profit_factor | 0.7511 |
| gross_win_rate | 0.4245 |
| sharpe_ratio | -6.6019 |
| sortino_ratio | -2.2654 |
| max_drawdown | 0.7875 |
| cagr | -0.6644 |
| net_avg_win | 42.3253 |
| net_avg_loss | -70.6838 |
| avg_hold_time_bars | 4.7170 |
| exposure | 0.1240 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
