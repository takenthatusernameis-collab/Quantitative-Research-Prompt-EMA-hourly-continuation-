# EMA Hourly Continuation — AGI/USDT P21_55

**Symbol:** AGI/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 425 |
| net_profit_factor | 0.4291 |
| net_win_rate | 0.4212 |
| gross_profit_factor | 0.7241 |
| gross_win_rate | 0.4235 |
| sharpe_ratio | -6.6068 |
| sortino_ratio | -2.5990 |
| max_drawdown | 0.8219 |
| cagr | -0.7137 |
| net_avg_win | 34.4234 |
| net_avg_loss | -58.3681 |
| avg_hold_time_bars | 8.0847 |
| exposure | 0.2863 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
