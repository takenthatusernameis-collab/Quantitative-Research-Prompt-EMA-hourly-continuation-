# EMA Hourly Continuation — ZEUS/USDT P50_144

**Symbol:** ZEUS/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 423 |
| net_profit_factor | 0.4684 |
| net_win_rate | 0.3381 |
| gross_profit_factor | 0.6362 |
| gross_win_rate | 0.3381 |
| sharpe_ratio | -8.5153 |
| sortino_ratio | -3.3327 |
| max_drawdown | 0.8966 |
| cagr | -0.7980 |
| net_avg_win | 54.7191 |
| net_avg_loss | -59.6675 |
| avg_hold_time_bars | 8.5603 |
| exposure | 0.3018 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
