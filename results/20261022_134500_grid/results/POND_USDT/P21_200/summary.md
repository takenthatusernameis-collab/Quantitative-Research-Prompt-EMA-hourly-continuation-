# EMA Hourly Continuation — POND/USDT P21_200

**Symbol:** POND/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 278 |
| net_profit_factor | 0.5556 |
| net_win_rate | 0.4173 |
| gross_profit_factor | 0.7594 |
| gross_win_rate | 0.4245 |
| sharpe_ratio | -4.2215 |
| sortino_ratio | -1.3378 |
| max_drawdown | 0.5894 |
| cagr | -0.4651 |
| net_avg_win | 62.0244 |
| net_avg_loss | -79.9422 |
| avg_hold_time_bars | 27.1439 |
| exposure | 0.6288 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
