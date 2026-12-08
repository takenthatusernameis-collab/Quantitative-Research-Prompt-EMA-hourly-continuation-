# EMA Hourly Continuation — MAV/USDT P20_26

**Symbol:** MAV/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 503 |
| net_profit_factor | 0.3709 |
| net_win_rate | 0.3837 |
| gross_profit_factor | 0.8770 |
| gross_win_rate | 0.4354 |
| sharpe_ratio | -10.4294 |
| sortino_ratio | -4.5110 |
| max_drawdown | 0.9594 |
| cagr | -0.8959 |
| net_avg_win | 29.2015 |
| net_avg_loss | -49.0203 |
| avg_hold_time_bars | 4.0199 |
| exposure | 0.1671 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
