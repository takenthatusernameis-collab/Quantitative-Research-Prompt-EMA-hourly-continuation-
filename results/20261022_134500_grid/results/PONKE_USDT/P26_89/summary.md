# EMA Hourly Continuation — PONKE/USDT P26_89

**Symbol:** PONKE/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 492 |
| net_profit_factor | 0.5372 |
| net_win_rate | 0.3984 |
| gross_profit_factor | 0.8530 |
| gross_win_rate | 0.4024 |
| sharpe_ratio | -7.7461 |
| sortino_ratio | -3.2301 |
| max_drawdown | 0.8943 |
| cagr | -0.7977 |
| net_avg_win | 52.7100 |
| net_avg_loss | -64.9674 |
| avg_hold_time_bars | 7.2297 |
| exposure | 0.2940 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
