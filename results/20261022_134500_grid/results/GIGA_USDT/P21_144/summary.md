# EMA Hourly Continuation — GIGA/USDT P21_144

**Symbol:** GIGA/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 308 |
| net_profit_factor | 0.5864 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.7833 |
| gross_win_rate | 0.4318 |
| sharpe_ratio | -4.1664 |
| sortino_ratio | -1.3934 |
| max_drawdown | 0.6042 |
| cagr | -0.4780 |
| net_avg_win | 63.6550 |
| net_avg_loss | -81.4084 |
| avg_hold_time_bars | 21.2273 |
| exposure | 0.5404 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
