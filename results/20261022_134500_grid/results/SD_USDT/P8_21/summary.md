# EMA Hourly Continuation — SD/USDT P8_21

**Symbol:** SD/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 772 |
| net_profit_factor | 0.3081 |
| net_win_rate | 0.3679 |
| gross_profit_factor | 0.6267 |
| gross_win_rate | 0.3925 |
| sharpe_ratio | -12.9148 |
| sortino_ratio | -6.8069 |
| max_drawdown | 0.9919 |
| cagr | -0.9688 |
| net_avg_win | 15.5516 |
| net_avg_loss | -29.3713 |
| avg_hold_time_bars | 4.4223 |
| exposure | 0.2822 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
