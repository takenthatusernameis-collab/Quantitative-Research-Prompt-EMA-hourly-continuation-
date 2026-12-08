# EMA Hourly Continuation — ELA/USDT P50_55

**Symbol:** ELA/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 506 |
| net_profit_factor | 0.1251 |
| net_win_rate | 0.2747 |
| gross_profit_factor | 0.4554 |
| gross_win_rate | 0.3320 |
| sharpe_ratio | -15.0224 |
| sortino_ratio | -6.7625 |
| max_drawdown | 0.9938 |
| cagr | -0.9752 |
| net_avg_win | 10.2259 |
| net_avg_loss | -30.9489 |
| avg_hold_time_bars | 2.2391 |
| exposure | 0.0944 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
