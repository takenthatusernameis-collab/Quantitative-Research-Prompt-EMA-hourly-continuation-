# EMA Hourly Continuation — XRD/USDT P55_144

**Symbol:** XRD/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 222 |
| net_profit_factor | 0.5084 |
| net_win_rate | 0.4324 |
| gross_profit_factor | 0.8061 |
| gross_win_rate | 0.4505 |
| sharpe_ratio | -3.8759 |
| sortino_ratio | -1.0924 |
| max_drawdown | 0.5430 |
| cagr | -0.4099 |
| net_avg_win | 55.4188 |
| net_avg_loss | -83.0495 |
| avg_hold_time_bars | 15.9324 |
| exposure | 0.2948 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
