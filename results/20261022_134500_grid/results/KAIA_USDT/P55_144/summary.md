# EMA Hourly Continuation — KAIA/USDT P55_144

**Symbol:** KAIA/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 299 |
| net_profit_factor | 0.4615 |
| net_win_rate | 0.4649 |
| gross_profit_factor | 1.0145 |
| gross_win_rate | 0.4950 |
| sharpe_ratio | -5.4885 |
| sortino_ratio | -1.8057 |
| max_drawdown | 0.7079 |
| cagr | -0.5857 |
| net_avg_win | 43.4064 |
| net_avg_loss | -81.7032 |
| avg_hold_time_bars | 9.5953 |
| exposure | 0.2371 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
