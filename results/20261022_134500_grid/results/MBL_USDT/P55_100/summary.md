# EMA Hourly Continuation — MBL/USDT P55_100

**Symbol:** MBL/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 395 |
| net_profit_factor | 0.2172 |
| net_win_rate | 0.3241 |
| gross_profit_factor | 0.5336 |
| gross_win_rate | 0.3443 |
| sharpe_ratio | -10.7491 |
| sortino_ratio | -4.1279 |
| max_drawdown | 0.9450 |
| cagr | -0.8760 |
| net_avg_win | 20.4601 |
| net_avg_loss | -45.1662 |
| avg_hold_time_bars | 8.1494 |
| exposure | 0.2661 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
