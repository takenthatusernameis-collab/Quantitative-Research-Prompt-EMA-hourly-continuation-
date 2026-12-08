# EMA Hourly Continuation — ADX/USDT P8_100

**Symbol:** ADX/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 359 |
| net_profit_factor | 0.5294 |
| net_win_rate | 0.4652 |
| gross_profit_factor | 0.9253 |
| gross_win_rate | 0.4735 |
| sharpe_ratio | -5.0908 |
| sortino_ratio | -1.8225 |
| max_drawdown | 0.7135 |
| cagr | -0.5948 |
| net_avg_win | 47.8199 |
| net_avg_loss | -78.5657 |
| avg_hold_time_bars | 20.3677 |
| exposure | 0.6093 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
