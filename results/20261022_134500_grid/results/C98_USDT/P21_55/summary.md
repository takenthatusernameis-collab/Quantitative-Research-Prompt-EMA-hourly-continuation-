# EMA Hourly Continuation — C98/USDT P21_55

**Symbol:** C98/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 495 |
| net_profit_factor | 0.4749 |
| net_win_rate | 0.4424 |
| gross_profit_factor | 0.8339 |
| gross_win_rate | 0.4626 |
| sharpe_ratio | -6.8034 |
| sortino_ratio | -2.8945 |
| max_drawdown | 0.8597 |
| cagr | -0.7527 |
| net_avg_win | 35.2086 |
| net_avg_loss | -58.8231 |
| avg_hold_time_bars | 6.4121 |
| exposure | 0.2645 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
