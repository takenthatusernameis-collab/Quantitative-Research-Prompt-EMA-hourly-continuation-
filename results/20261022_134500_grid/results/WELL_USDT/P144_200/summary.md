# EMA Hourly Continuation — WELL/USDT P144_200

**Symbol:** WELL/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 179 |
| net_profit_factor | 0.3899 |
| net_win_rate | 0.3966 |
| gross_profit_factor | 0.7519 |
| gross_win_rate | 0.4246 |
| sharpe_ratio | -5.1264 |
| sortino_ratio | -1.3266 |
| max_drawdown | 0.5965 |
| cagr | -0.4755 |
| net_avg_win | 52.8081 |
| net_avg_loss | -89.0505 |
| avg_hold_time_bars | 6.4525 |
| exposure | 0.0963 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
