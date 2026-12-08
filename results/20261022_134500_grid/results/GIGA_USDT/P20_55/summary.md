# EMA Hourly Continuation — GIGA/USDT P20_55

**Symbol:** GIGA/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 518 |
| net_profit_factor | 0.5612 |
| net_win_rate | 0.4208 |
| gross_profit_factor | 0.8362 |
| gross_win_rate | 0.4344 |
| sharpe_ratio | -6.6195 |
| sortino_ratio | -2.8773 |
| max_drawdown | 0.8570 |
| cagr | -0.7424 |
| net_avg_win | 49.6612 |
| net_avg_loss | -64.3002 |
| avg_hold_time_bars | 6.1757 |
| exposure | 0.2644 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
