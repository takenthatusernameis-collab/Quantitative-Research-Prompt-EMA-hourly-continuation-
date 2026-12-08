# EMA Hourly Continuation — LYX/USDT P89_144

**Symbol:** LYX/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 290 |
| net_profit_factor | 0.3828 |
| net_win_rate | 0.3724 |
| gross_profit_factor | 0.5778 |
| gross_win_rate | 0.3793 |
| sharpe_ratio | -6.2817 |
| sortino_ratio | -2.0459 |
| max_drawdown | 0.7357 |
| cagr | -0.6211 |
| net_avg_win | 42.2343 |
| net_avg_loss | -65.4662 |
| avg_hold_time_bars | 6.1621 |
| exposure | 0.1489 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
