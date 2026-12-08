# EMA Hourly Continuation — ADX/USDT P89_200

**Symbol:** ADX/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 213 |
| net_profit_factor | 0.6912 |
| net_win_rate | 0.5211 |
| gross_profit_factor | 1.1677 |
| gross_win_rate | 0.5399 |
| sharpe_ratio | -2.2323 |
| sortino_ratio | -0.6246 |
| max_drawdown | 0.3514 |
| cagr | -0.2591 |
| net_avg_win | 67.9473 |
| net_avg_loss | -106.9703 |
| avg_hold_time_bars | 10.1362 |
| exposure | 0.1799 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
