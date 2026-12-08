# EMA Hourly Continuation — GIGA/USDT P26_144

**Symbol:** GIGA/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 301 |
| net_profit_factor | 0.6203 |
| net_win_rate | 0.4485 |
| gross_profit_factor | 0.8243 |
| gross_win_rate | 0.4485 |
| sharpe_ratio | -3.6228 |
| sortino_ratio | -1.2003 |
| max_drawdown | 0.5632 |
| cagr | -0.4295 |
| net_avg_win | 65.2760 |
| net_avg_loss | -85.5779 |
| avg_hold_time_bars | 19.6346 |
| exposure | 0.4885 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
