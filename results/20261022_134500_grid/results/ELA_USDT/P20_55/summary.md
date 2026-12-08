# EMA Hourly Continuation — ELA/USDT P20_55

**Symbol:** ELA/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 599 |
| net_profit_factor | 0.3116 |
| net_win_rate | 0.3656 |
| gross_profit_factor | 0.5766 |
| gross_win_rate | 0.3756 |
| sharpe_ratio | -10.8208 |
| sortino_ratio | -5.0449 |
| max_drawdown | 0.9697 |
| cagr | -0.9204 |
| net_avg_win | 20.0203 |
| net_avg_loss | -37.0315 |
| avg_hold_time_bars | 5.2705 |
| exposure | 0.2631 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
