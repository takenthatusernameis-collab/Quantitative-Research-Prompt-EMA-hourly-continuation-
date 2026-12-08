# EMA Hourly Continuation — CHILLGUY/USDT P50_100

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 352 |
| net_profit_factor | 0.5991 |
| net_win_rate | 0.4574 |
| gross_profit_factor | 0.8687 |
| gross_win_rate | 0.4631 |
| sharpe_ratio | -4.1404 |
| sortino_ratio | -1.4910 |
| max_drawdown | 0.6243 |
| cagr | -0.5013 |
| net_avg_win | 57.0360 |
| net_avg_loss | -80.2454 |
| avg_hold_time_bars | 7.1648 |
| exposure | 0.2102 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
