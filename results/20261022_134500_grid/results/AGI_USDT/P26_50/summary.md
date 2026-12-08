# EMA Hourly Continuation — AGI/USDT P26_50

**Symbol:** AGI/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 439 |
| net_profit_factor | 0.3818 |
| net_win_rate | 0.4077 |
| gross_profit_factor | 0.7642 |
| gross_win_rate | 0.4169 |
| sharpe_ratio | -7.9133 |
| sortino_ratio | -3.1736 |
| max_drawdown | 0.8812 |
| cagr | -0.7876 |
| net_avg_win | 30.3714 |
| net_avg_loss | -54.7630 |
| avg_hold_time_bars | 5.9203 |
| exposure | 0.2166 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
