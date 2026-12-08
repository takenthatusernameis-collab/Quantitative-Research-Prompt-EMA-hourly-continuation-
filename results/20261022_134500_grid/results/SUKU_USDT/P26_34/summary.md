# EMA Hourly Continuation — SUKU/USDT P26_34

**Symbol:** SUKU/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 888 |
| net_profit_factor | 0.2594 |
| net_win_rate | 0.3615 |
| gross_profit_factor | 0.8340 |
| gross_win_rate | 0.4234 |
| sharpe_ratio | -11.1369 |
| sortino_ratio | -4.7518 |
| max_drawdown | 0.9980 |
| cagr | -0.9146 |
| net_avg_win | 10.8913 |
| net_avg_loss | -23.7661 |
| avg_hold_time_bars | 3.6813 |
| exposure | 0.1486 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
