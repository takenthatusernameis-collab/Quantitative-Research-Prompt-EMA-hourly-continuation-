# EMA Hourly Continuation — BRISE/USDT P50_100

**Symbol:** BRISE/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 424 |
| net_profit_factor | 0.3155 |
| net_win_rate | 0.3042 |
| gross_profit_factor | 0.5309 |
| gross_win_rate | 0.3066 |
| sharpe_ratio | -10.4659 |
| sortino_ratio | -4.1950 |
| max_drawdown | 0.9341 |
| cagr | -0.8615 |
| net_avg_win | 33.3442 |
| net_avg_loss | -46.2196 |
| avg_hold_time_bars | 4.8939 |
| exposure | 0.1729 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
