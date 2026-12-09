# EMA Hourly Continuation — MAPO/USDT P26_89

**Symbol:** MAPO/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 343 |
| net_profit_factor | 0.2884 |
| net_win_rate | 0.3499 |
| gross_profit_factor | 0.6178 |
| gross_win_rate | 0.3644 |
| sharpe_ratio | -9.3282 |
| sortino_ratio | -3.3433 |
| max_drawdown | 0.9102 |
| cagr | -0.8193 |
| net_avg_win | 30.5240 |
| net_avg_loss | -56.9632 |
| avg_hold_time_bars | 11.6385 |
| exposure | 0.3327 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
