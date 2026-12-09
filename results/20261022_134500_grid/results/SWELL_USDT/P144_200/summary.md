# EMA Hourly Continuation — SWELL/USDT P144_200

**Symbol:** SWELL/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 309 |
| net_profit_factor | 0.4212 |
| net_win_rate | 0.4013 |
| gross_profit_factor | 0.7263 |
| gross_win_rate | 0.4078 |
| sharpe_ratio | -6.7020 |
| sortino_ratio | -2.2565 |
| max_drawdown | 0.7815 |
| cagr | -0.6690 |
| net_avg_win | 45.7759 |
| net_avg_loss | -72.8494 |
| avg_hold_time_bars | 4.2751 |
| exposure | 0.1101 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
