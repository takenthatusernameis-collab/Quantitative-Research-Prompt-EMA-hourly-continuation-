# EMA Hourly Continuation — C98/USDT P50_200

**Symbol:** C98/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 224 |
| net_profit_factor | 0.6934 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.0013 |
| gross_win_rate | 0.5045 |
| sharpe_ratio | -2.1386 |
| sortino_ratio | -0.6124 |
| max_drawdown | 0.3567 |
| cagr | -0.2515 |
| net_avg_win | 66.1532 |
| net_avg_loss | -95.3973 |
| avg_hold_time_bars | 22.0893 |
| exposure | 0.4123 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
