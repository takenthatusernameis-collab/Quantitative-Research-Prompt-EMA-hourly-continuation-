# EMA Hourly Continuation — ELA/USDT P55_200

**Symbol:** ELA/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 259 |
| net_profit_factor | 0.4574 |
| net_win_rate | 0.4093 |
| gross_profit_factor | 0.6941 |
| gross_win_rate | 0.4170 |
| sharpe_ratio | -4.8838 |
| sortino_ratio | -1.4958 |
| max_drawdown | 0.6298 |
| cagr | -0.5119 |
| net_avg_win | 49.7525 |
| net_avg_loss | -75.3565 |
| avg_hold_time_bars | 17.7606 |
| exposure | 0.3833 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
