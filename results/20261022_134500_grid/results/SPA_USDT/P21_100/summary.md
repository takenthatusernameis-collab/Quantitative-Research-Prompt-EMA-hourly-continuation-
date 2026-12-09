# EMA Hourly Continuation — SPA/USDT P21_100

**Symbol:** SPA/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 398 |
| net_profit_factor | 0.4157 |
| net_win_rate | 0.4121 |
| gross_profit_factor | 0.7418 |
| gross_win_rate | 0.4246 |
| sharpe_ratio | -6.7471 |
| sortino_ratio | -2.5704 |
| max_drawdown | 0.8203 |
| cagr | -0.7124 |
| net_avg_win | 35.5145 |
| net_avg_loss | -59.8729 |
| avg_hold_time_bars | 11.7312 |
| exposure | 0.3891 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
