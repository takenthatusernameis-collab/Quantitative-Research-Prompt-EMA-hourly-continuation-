# EMA Hourly Continuation — NAVX/USDT P20_26

**Symbol:** NAVX/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 649 |
| net_profit_factor | 0.2393 |
| net_win_rate | 0.3143 |
| gross_profit_factor | 0.6104 |
| gross_win_rate | 0.3513 |
| sharpe_ratio | -15.1085 |
| sortino_ratio | -7.5114 |
| max_drawdown | 0.9956 |
| cagr | -0.9808 |
| net_avg_win | 15.3500 |
| net_avg_loss | -29.4090 |
| avg_hold_time_bars | 2.9168 |
| exposure | 0.1578 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
