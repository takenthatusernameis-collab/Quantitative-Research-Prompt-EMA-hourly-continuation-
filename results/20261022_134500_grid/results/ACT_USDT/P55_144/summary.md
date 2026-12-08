# EMA Hourly Continuation — ACT/USDT P55_144

**Symbol:** ACT/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 223 |
| net_profit_factor | 0.6024 |
| net_win_rate | 0.4619 |
| gross_profit_factor | 0.8670 |
| gross_win_rate | 0.4619 |
| sharpe_ratio | -3.2733 |
| sortino_ratio | -0.9276 |
| max_drawdown | 0.4980 |
| cagr | -0.3598 |
| net_avg_win | 67.2373 |
| net_avg_loss | -95.8020 |
| avg_hold_time_bars | 17.8834 |
| exposure | 0.3323 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
