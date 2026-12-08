# EMA Hourly Continuation — MAV/USDT P26_200

**Symbol:** MAV/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 187 |
| net_profit_factor | 0.8099 |
| net_win_rate | 0.5294 |
| gross_profit_factor | 1.1399 |
| gross_win_rate | 0.5294 |
| sharpe_ratio | -1.2194 |
| sortino_ratio | -0.3174 |
| max_drawdown | 0.3004 |
| cagr | -0.1421 |
| net_avg_win | 82.0923 |
| net_avg_loss | -114.0317 |
| avg_hold_time_bars | 40.6898 |
| exposure | 0.6289 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
