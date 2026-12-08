# EMA Hourly Continuation — SPX/USDT P100_200

**Symbol:** SPX/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 239 |
| net_profit_factor | 0.5196 |
| net_win_rate | 0.4184 |
| gross_profit_factor | 0.7677 |
| gross_win_rate | 0.4310 |
| sharpe_ratio | -4.4042 |
| sortino_ratio | -1.2803 |
| max_drawdown | 0.5838 |
| cagr | -0.4665 |
| net_avg_win | 62.7487 |
| net_avg_loss | -86.8730 |
| avg_hold_time_bars | 9.1799 |
| exposure | 0.1813 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
