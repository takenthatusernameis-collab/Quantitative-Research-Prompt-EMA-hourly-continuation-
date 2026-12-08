# EMA Hourly Continuation — PORTAL/USDT P34_100

**Symbol:** PORTAL/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 420 |
| net_profit_factor | 0.6407 |
| net_win_rate | 0.4786 |
| gross_profit_factor | 0.9657 |
| gross_win_rate | 0.4905 |
| sharpe_ratio | -3.9050 |
| sortino_ratio | -1.5428 |
| max_drawdown | 0.6501 |
| cagr | -0.5115 |
| net_avg_win | 55.4622 |
| net_avg_loss | -79.4531 |
| avg_hold_time_bars | 8.2476 |
| exposure | 0.2887 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
