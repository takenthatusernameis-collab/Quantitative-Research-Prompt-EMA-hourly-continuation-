# EMA Hourly Continuation — F/USDT P8_100

**Symbol:** F/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 407 |
| net_profit_factor | 0.6098 |
| net_win_rate | 0.4595 |
| gross_profit_factor | 0.9277 |
| gross_win_rate | 0.4693 |
| sharpe_ratio | -4.7593 |
| sortino_ratio | -1.8205 |
| max_drawdown | 0.7103 |
| cagr | -0.5844 |
| net_avg_win | 58.4673 |
| net_avg_loss | -81.4987 |
| avg_hold_time_bars | 19.4988 |
| exposure | 0.6613 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
