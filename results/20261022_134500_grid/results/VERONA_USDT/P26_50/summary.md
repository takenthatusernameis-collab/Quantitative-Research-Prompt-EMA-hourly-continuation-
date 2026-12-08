# EMA Hourly Continuation — VERONA/USDT P26_50

**Symbol:** VERONA/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 380 |
| net_profit_factor | 0.3183 |
| net_win_rate | 0.3737 |
| gross_profit_factor | 0.6283 |
| gross_win_rate | 0.4026 |
| sharpe_ratio | -8.5772 |
| sortino_ratio | -3.2198 |
| max_drawdown | 0.8898 |
| cagr | -0.7973 |
| net_avg_win | 29.1919 |
| net_avg_loss | -54.7122 |
| avg_hold_time_bars | 5.2711 |
| exposure | 0.1669 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
