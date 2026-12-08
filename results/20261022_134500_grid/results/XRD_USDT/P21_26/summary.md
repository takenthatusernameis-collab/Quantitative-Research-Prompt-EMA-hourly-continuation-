# EMA Hourly Continuation — XRD/USDT P21_26

**Symbol:** XRD/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 647 |
| net_profit_factor | 0.1902 |
| net_win_rate | 0.2952 |
| gross_profit_factor | 0.5202 |
| gross_win_rate | 0.3308 |
| sharpe_ratio | -15.9288 |
| sortino_ratio | -7.9967 |
| max_drawdown | 0.9971 |
| cagr | -0.9857 |
| net_avg_win | 12.2568 |
| net_avg_loss | -26.9985 |
| avg_hold_time_bars | 2.7450 |
| exposure | 0.1480 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
