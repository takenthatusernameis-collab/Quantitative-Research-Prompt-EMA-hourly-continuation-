# EMA Hourly Continuation — SUPRA/USDT P12_21

**Symbol:** SUPRA/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 913 |
| net_profit_factor | 0.4446 |
| net_win_rate | 0.3560 |
| gross_profit_factor | 0.8584 |
| gross_win_rate | 0.3713 |
| sharpe_ratio | -14.6536 |
| sortino_ratio | -8.5335 |
| max_drawdown | 0.9973 |
| cagr | -0.9863 |
| net_avg_win | 24.5626 |
| net_avg_loss | -30.5352 |
| avg_hold_time_bars | 2.2979 |
| exposure | 0.1748 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
