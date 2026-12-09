# EMA Hourly Continuation — TOKEN/USDT P20_100

**Symbol:** TOKEN/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 364 |
| net_profit_factor | 0.5847 |
| net_win_rate | 0.4890 |
| gross_profit_factor | 0.9138 |
| gross_win_rate | 0.4890 |
| sharpe_ratio | -4.1086 |
| sortino_ratio | -1.4759 |
| max_drawdown | 0.6321 |
| cagr | -0.5181 |
| net_avg_win | 50.0049 |
| net_avg_loss | -81.8372 |
| avg_hold_time_bars | 14.8599 |
| exposure | 0.4507 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
