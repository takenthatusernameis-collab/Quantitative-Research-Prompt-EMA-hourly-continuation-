# EMA Hourly Continuation — SUKU/USDT P20_100

**Symbol:** SUKU/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 671 |
| net_profit_factor | 0.5761 |
| net_win_rate | 0.4352 |
| gross_profit_factor | 0.9115 |
| gross_win_rate | 0.4486 |
| sharpe_ratio | -5.2634 |
| sortino_ratio | -1.9163 |
| max_drawdown | 0.9030 |
| cagr | -0.6009 |
| net_avg_win | 41.9110 |
| net_avg_loss | -56.0474 |
| avg_hold_time_bars | 12.9449 |
| exposure | 0.3948 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
