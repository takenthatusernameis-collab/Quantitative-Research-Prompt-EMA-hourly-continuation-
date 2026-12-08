# EMA Hourly Continuation — ORDER/USDT P21_26

**Symbol:** ORDER/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 604 |
| net_profit_factor | 0.2296 |
| net_win_rate | 0.3477 |
| gross_profit_factor | 0.5830 |
| gross_win_rate | 0.4123 |
| sharpe_ratio | -13.5293 |
| sortino_ratio | -6.5092 |
| max_drawdown | 0.9905 |
| cagr | -0.9664 |
| net_avg_win | 14.0574 |
| net_avg_loss | -32.6304 |
| avg_hold_time_bars | 2.5894 |
| exposure | 0.1303 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
