# EMA Hourly Continuation — SUPRA/USDT P8_20

**Symbol:** SUPRA/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1046 |
| net_profit_factor | 0.5075 |
| net_win_rate | 0.3595 |
| gross_profit_factor | 0.9212 |
| gross_win_rate | 0.3671 |
| sharpe_ratio | -14.9486 |
| sortino_ratio | -9.1988 |
| max_drawdown | 0.9984 |
| cagr | -0.9905 |
| net_avg_win | 27.3564 |
| net_avg_loss | -30.2524 |
| avg_hold_time_bars | 2.5249 |
| exposure | 0.2201 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
