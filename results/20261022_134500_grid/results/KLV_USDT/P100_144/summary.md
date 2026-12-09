# EMA Hourly Continuation — KLV/USDT P100_144

**Symbol:** KLV/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 201 |
| net_profit_factor | 0.3286 |
| net_win_rate | 0.3831 |
| gross_profit_factor | 0.7407 |
| gross_win_rate | 0.4129 |
| sharpe_ratio | -6.1959 |
| sortino_ratio | -1.6868 |
| max_drawdown | 0.7178 |
| cagr | -0.5796 |
| net_avg_win | 44.1727 |
| net_avg_loss | -83.4672 |
| avg_hold_time_bars | 10.2239 |
| exposure | 0.1713 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
