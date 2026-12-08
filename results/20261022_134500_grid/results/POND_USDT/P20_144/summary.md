# EMA Hourly Continuation — POND/USDT P20_144

**Symbol:** POND/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 323 |
| net_profit_factor | 0.4312 |
| net_win_rate | 0.3839 |
| gross_profit_factor | 0.6465 |
| gross_win_rate | 0.3870 |
| sharpe_ratio | -5.9499 |
| sortino_ratio | -2.0297 |
| max_drawdown | 0.7380 |
| cagr | -0.6192 |
| net_avg_win | 44.8456 |
| net_avg_loss | -64.8062 |
| avg_hold_time_bars | 22.3622 |
| exposure | 0.6019 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
