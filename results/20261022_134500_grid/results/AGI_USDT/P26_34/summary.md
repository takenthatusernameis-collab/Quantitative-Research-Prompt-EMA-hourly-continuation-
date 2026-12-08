# EMA Hourly Continuation — AGI/USDT P26_34

**Symbol:** AGI/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 473 |
| net_profit_factor | 0.2611 |
| net_win_rate | 0.3932 |
| gross_profit_factor | 0.8223 |
| gross_win_rate | 0.4313 |
| sharpe_ratio | -10.1137 |
| sortino_ratio | -4.2209 |
| max_drawdown | 0.9500 |
| cagr | -0.8868 |
| net_avg_win | 18.0356 |
| net_avg_loss | -44.7691 |
| avg_hold_time_bars | 3.6977 |
| exposure | 0.1457 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
