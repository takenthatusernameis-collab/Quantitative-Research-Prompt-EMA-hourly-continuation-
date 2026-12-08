# EMA Hourly Continuation — ELA/USDT P21_144

**Symbol:** ELA/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 365 |
| net_profit_factor | 0.4266 |
| net_win_rate | 0.3945 |
| gross_profit_factor | 0.6234 |
| gross_win_rate | 0.3945 |
| sharpe_ratio | -6.1004 |
| sortino_ratio | -2.2058 |
| max_drawdown | 0.7691 |
| cagr | -0.6570 |
| net_avg_win | 39.7311 |
| net_avg_loss | -60.6896 |
| avg_hold_time_bars | 16.1452 |
| exposure | 0.4911 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
