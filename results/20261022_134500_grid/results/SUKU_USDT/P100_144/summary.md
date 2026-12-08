# EMA Hourly Continuation — SUKU/USDT P100_144

**Symbol:** SUKU/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 469 |
| net_profit_factor | 0.4354 |
| net_win_rate | 0.3966 |
| gross_profit_factor | 0.8639 |
| gross_win_rate | 0.4136 |
| sharpe_ratio | -6.4649 |
| sortino_ratio | -1.9824 |
| max_drawdown | 0.9140 |
| cagr | -0.6235 |
| net_avg_win | 37.8966 |
| net_avg_loss | -57.2031 |
| avg_hold_time_bars | 6.1940 |
| exposure | 0.1320 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
