# EMA Hourly Continuation — DMTR/USDT P8_100

**Symbol:** DMTR/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 400 |
| net_profit_factor | 0.5580 |
| net_win_rate | 0.4150 |
| gross_profit_factor | 0.8047 |
| gross_win_rate | 0.4325 |
| sharpe_ratio | -5.4961 |
| sortino_ratio | -2.0795 |
| max_drawdown | 0.7560 |
| cagr | -0.6350 |
| net_avg_win | 56.9256 |
| net_avg_loss | -72.3713 |
| avg_hold_time_bars | 17.0975 |
| exposure | 0.5699 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
