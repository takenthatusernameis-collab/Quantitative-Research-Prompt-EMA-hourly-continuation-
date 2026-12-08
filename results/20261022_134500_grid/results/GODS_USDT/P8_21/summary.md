# EMA Hourly Continuation — GODS/USDT P8_21

**Symbol:** GODS/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 675 |
| net_profit_factor | 0.3252 |
| net_win_rate | 0.4311 |
| gross_profit_factor | 0.8286 |
| gross_win_rate | 0.4963 |
| sharpe_ratio | -10.3838 |
| sortino_ratio | -5.1740 |
| max_drawdown | 0.9745 |
| cagr | -0.9275 |
| net_avg_win | 16.1029 |
| net_avg_loss | -37.5295 |
| avg_hold_time_bars | 4.3452 |
| exposure | 0.2444 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
