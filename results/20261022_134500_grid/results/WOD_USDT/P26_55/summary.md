# EMA Hourly Continuation — WOD/USDT P26_55

**Symbol:** WOD/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 469 |
| net_profit_factor | 0.4062 |
| net_win_rate | 0.4392 |
| gross_profit_factor | 0.9269 |
| gross_win_rate | 0.4755 |
| sharpe_ratio | -6.8745 |
| sortino_ratio | -2.7965 |
| max_drawdown | 0.8578 |
| cagr | -0.7567 |
| net_avg_win | 28.4212 |
| net_avg_loss | -54.7986 |
| avg_hold_time_bars | 5.3881 |
| exposure | 0.2106 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
